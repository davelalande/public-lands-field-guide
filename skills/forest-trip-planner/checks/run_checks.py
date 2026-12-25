#!/usr/bin/env python3
"""run_checks.py - checks for the Forest Trip Planner skill.

  python run_checks.py            offline checks only (no network): the skill text, the link shape, the words
  python run_checks.py --live     also the live, read-only checks (plain GET of public files, one tools/list POST)
  python run_checks.py n2 o3      run only those
Exit code 0 = all passed, 1 = at least one failed.

Offline checks (o1 to o10) read only SKILL.md (1.1.0: areas, moves, loop / stay / two-forest links). Live checks (n1 to n7) are plain GETs, paced, one fixed User-Agent.
Python 3.8+, standard library only.
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(HERE, "..", "SKILL.md")
SITE = "https://davelalande.com"
UA = "aa-skill/1 (+https://davelalande.com/skill/) forest-trip-planner-checks/1.1.7"
TEXT = open(SKILL, encoding="utf-8").read()
BODY = TEXT.split("---", 2)[2] if TEXT.startswith("---") else TEXT
STANDING = [
    "These are possible camps, not reservations. Some will be taken, and you will find others.",
    "Every distance is a straight line, not the road. The drive is longer.",
    "The nearest mapped road is not always the way in. This is the record, not today's condition. Check with the ranger district.",
]
# words the skill may only use when it tells the reader NOT to say them
NEVER_BLOCK = re.search(r"^## Never say\n(.*?)(?=^## )", BODY, re.S | re.M)
NEVER_TEXT = NEVER_BLOCK.group(1) if NEVER_BLOCK else ""
BANNED = ["passable", "legal", "safe", "can make it", "you may camp", "guarantee", "water sources", "national park guide",
          "@grok", "@all", "commission", "Subaru",
          "clear skies ahead", "best weather", "smoke-free", "clean air", "good to go", "worth the drive"]
OLD_RULE = ["has room for", "finishes at the other", "farthest west", "westernmost", "nearest unused", "two backups", "two backup", "within 15 mi", "within 15 straight", "within 15 miles"]
# a link someone made before 1.1: two backups, no x, s, f2 or o. It must still parse with the same reader.
OLD_LINK = "https://davelalande.com/planner/?forest=san-juan-national-forest&n=south-mineral-dispersed-area-co-37820n107714w~dispersed-camping-co-37390n106843w~dispersed-camping-co-37391n106840w,dispersed-campsite-co-37283n107172w~dispersed-camping-co-37397n106832w~buckles-dispersed-campground-co-37087n106838w&v=hc"
_last = [0.0]


def get(path):
    wait = 0.5 - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()
    req = urllib.request.Request(path if path.startswith("http") else SITE + path, headers={"User-Agent": UA, "X-AA-Test": "1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read()


def o1():
    m = re.search(r"^name:\s*(\S+)\s*$", TEXT, re.M)
    v = re.search(r'^  version:\s*"?([\d.]+)"?\s*$', TEXT, re.M)
    ok = bool(m and m.group(1) == "forest-trip-planner" and v)
    return ok, "name %s, version %s" % (m and m.group(1), v and v.group(1))


def o2():
    bad = []
    stripped = BODY.replace(NEVER_TEXT, "")
    for w in BANNED:
        if re.search(r"\b%s\b" % re.escape(w), stripped, re.I):
            bad.append(w)
    return not bad, "banned words outside the Never say block: %s" % (bad or "none")


def o3():
    missing = [s for s in STANDING if s not in TEXT]
    return not missing, "standing lines missing: %d" % len(missing)


def read_link(url):
    """read a planner link the way the page does: stops, backups, nights per stop, shape, second forest, forest order"""
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    one = lambda k: q[k][0] if k in q else None
    def stops(v):
        return [n.split("~") for n in v.split(",")] if v else []
    n1, n2 = stops(one("n")), stops(one("n2"))
    x = [int(t) for t in one("x").split(".")] if one("x") else None
    o = one("o")
    total = len(n1) + len(n2)
    problems = []
    if not (one("forest") or "").endswith(("national-forest", "national-forests")):
        problems.append("forest slug")
    if one("v") not in (None, "car", "awd", "hc", "4x4"):
        problems.append("vehicle")
    if any(len(s) > 4 for s in n1 + n2):
        problems.append("more than 3 backups")
    if x is not None and (len(x) != total or any(not 1 <= v <= 5 for v in x)):
        problems.append("x does not match the stops, or is outside 1 to 5")
    if one("s") not in (None, "l", "o", "s"):
        problems.append("s")
    if n2 and (not one("f2") or not o or len(o) != total or o.count("1") != len(n1) or o.count("2") != len(n2)):
        problems.append("f2/n2/o do not agree")
    if o and not n2:
        problems.append("o without f2")
    if len(url) > 1900:
        problems.append("link over 1900 characters")
    return {"stops": total, "nights": sum(x) if x else total, "shape": one("s") or "l", "forests": 2 if n2 else 1, "problems": problems, "backups": max((len(s) - 1 for s in n1 + n2), default=0)}


def o4():
    links = re.findall(r"https://davelalande\.com/planner/\?forest=[a-z-]+&n=[^\s`]+", TEXT)
    if not links:
        return False, "no example link"
    bad = [read_link(u)["problems"] for u in links if read_link(u)["problems"]]
    return not bad, "%d example links parse (%s)" % (len(links), bad or "no problems")


def o8():
    need = ["within 3 miles", "up to three backups", "10 to 45", "aiming for 25", "never more than 5", "3 nights in each area", "At most 3 forests", "Back to night 1's area", "Tomorrow's target", "at least 10 miles from every night already chosen", "heads toward the other end", "fee campground (not free)", "Home forest first",
            "No other free drive-up camp within 3 miles (straight line).", "This move crosses into", "(connector, only if your connector lists it"]
    missing = [t for t in need if t not in TEXT]
    old = [t for t in OLD_RULE if t in TEXT.lower()]
    return not missing and not old, "new rule words missing: %s; old rule words left: %s" % (missing or "none", old or "none")


def o9():
    """the three new link shapes in the text, and an old link, each read the same way"""
    links = re.findall(r"https://davelalande\.com/planner/\?forest=[a-z-]+&n=[^\s`]+", TEXT)
    kinds = {"loop": False, "stay": False, "two": False}
    for u in links:
        r = read_link(u)
        if r["forests"] == 2:
            kinds["two"] = kinds["two"] or not r["problems"]
        elif r["shape"] == "s":
            kinds["stay"] = kinds["stay"] or (not r["problems"] and r["nights"] == 7)
        elif "&x=" not in u:
            kinds["loop"] = kinds["loop"] or not r["problems"]
    old = read_link(OLD_LINK)
    ok = all(kinds.values()) and not old["problems"] and old["shape"] == "l" and old["backups"] == 2
    return ok, "loop %s, stay (7 nights) %s, two forests %s, old link reads as a loop with 2 backups: %s" % (kinds["loop"], kinds["stay"], kinds["two"], not old["problems"])


def o10():
    """every number in the rule equals the plan maker's constants: 3 mi, 3 backups, 10 to 45, aim 25, 5 nights, 3 forests, 15 far, 45 neighbor, 50 target"""
    want = {"3 miles": 3, "10 to 45": 1, "aiming for 25": 1, "never more than 5": 1, "At most 3 forests": 1, "out to 15 miles": 1, "within 45 miles": 1, "10 to 50 miles": 1, "up to 6 other areas": 1}
    missing = [k for k in want if k not in TEXT]
    wrong = [m for m in re.findall(r"within (\d+) miles", TEXT) if m not in ("3", "45")]
    return not missing and not wrong, "numbers missing: %s; unexpected 'within N miles': %s" % (missing or "none", wrong or "none")


def o5():
    ok = "Camp records: American Adventurer (davelalande.com)" in TEXT
    return ok, "credit line present: %s" % ok


def o6():
    for need in ("/trip-plans/plans.json", "/spring-2027/roads.json", "plan now, go in spring"):
        if need not in TEXT:
            return False, "missing %s" % need
    return True, "both data files and the winter line are named"


def o7():
    bad = [p for p in re.findall(r"https?://[^\s)`\"']+", TEXT) if not p.startswith(("https://davelalande.com", "https://tinycorp.ai"))]
    return not bad, "links outside davelalande.com / tinycorp.ai: %s" % (bad or "none")


def n1():
    s, b = get("/planner/f/index.json")
    d = json.loads(b)
    return s == 200 and len(d.get("forests", [])) > 100, "%d forests in the index" % len(d.get("forests", []))


def n2():
    s, b = get("/planner/SKILL.md")
    return s == 200 and b"name: forest-trip-planner" in b, "status %d" % s


def n3():
    s, b = get("/planner/f/san-juan-national-forest.json")
    d = json.loads(b)
    c = d["camps"][0]
    return s == 200 and all(k in c for k in ("s", "n", "la", "lo", "cost", "ct")), "%d camps" % len(d["camps"])


def n4():
    s, b = get("/spring-2027/roads.json")
    d = json.loads(b)
    return s == 200 and len(d["forests"]) == 65 and "credit" in d, "%d forests" % len(d["forests"])


def n5():
    s, b = get("/trip-plans/plans.json")
    d = json.loads(b)
    return s == 200 and d["count"] == len(d["forests"]) == 75, "%d trips" % len(d["forests"])


def n6():
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}).encode()
    req = urllib.request.Request(SITE + "/mcp", body, {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                                                         "MCP-Protocol-Version": "2025-11-25", "User-Agent": UA, "X-AA-Test": "1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read().decode("utf-8")
    m = re.search(r"data: (.*)", raw)
    names = [t["name"] for t in json.loads(m.group(1) if m else raw)["result"]["tools"]]
    need = ["road_to_camp", "camp_now"]
    have = [t for t in ("plan_forest_trip", "search_places") if t in names]
    return all(t in names for t in need), "%d tools; new ones listed: %s" % (len(names), have or "none yet")



def n7():
    link = re.search(r"https://davelalande\.com/trip/\?camps=([a-z0-9,-]+)&start=(\d{4}-\d{2}-\d{2})(?:&end=\d{4}-\d{2}-\d{2})?", BODY)
    if not link:
        return False, "no trip link example in SKILL.md"
    s, b = get("/trip/?" + link.group(0).split("?", 1)[1])
    page = b.decode("utf-8")
    slugs = link.group(1).split(",")
    gone = [x for x in slugs if get("/api/camps/" + x)[0] != 200]
    return s == 200 and "qs.get('camps')" in page and "qs.get('start')" in page and "This link holds " in page and "Road closed" in page and "No camping" in page and not gone, "%d camps in the example; the page reads camps and start, has the words for a closure and links to the camps past 12" % len(slugs)


OFFLINE = [("o1", "name and version", o1), ("o2", "banned words", o2), ("o3", "standing lines", o3), ("o4", "example link parses", o4),
           ("o5", "credit line", o5), ("o6", "data files named", o6), ("o7", "links stay on our two sites", o7),
           ("o8", "new rule in, old rule out", o8), ("o9", "loop, stay, two-forest and old links read", o9), ("o10", "numbers match the plan maker", o10)]
LIVE = [("n1", "forest index", n1), ("n2", "planner SKILL.md is served", n2), ("n3", "one pack has the fields", n3),
        ("n4", "roads.json: 65 forests", n4), ("n5", "plans.json: 75 trips", n5), ("n6", "tools/list has the tools the skill names", n6),
        ("n7", "the trip link opens a page that reads it", n7)]


def main():
    args = sys.argv[1:]
    live = "--live" in args
    want = [a for a in args if not a.startswith("--")]
    failed = 0
    for cid, label, fn in OFFLINE + (LIVE if live or any(w.startswith("n") for w in want) else []):
        if want and cid not in want:
            continue
        try:
            ok, note = fn()
        except Exception as e:
            ok, note = False, "%s: %s" % (type(e).__name__, e)
        print("%s %s  %s: %s" % ("PASS" if ok else "FAIL", cid, label, note))
        failed += 0 if ok else 1
    print("%d failed" % failed)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
