#!/usr/bin/env python3
"""run_checks.py - live, read-only checks that this skill tells the truth about the LIVE Dispersed 3D 2027.

Every check is a plain GET of a public file (plus the connector's read-only tools/list). Nothing drives the truck, makes a
seat or submits anything; the ?ai=1 hook is checked by reading what the docs say about it. One fixed User-Agent. Python 3.8+, standard library only.

  python run_checks.py          run all
  python run_checks.py c3 c7    run only those
Exit code 0 = all passed (a retired check does not count), 1 = at least one failed.

c10 (the current Week's file in data/weeks/index.json) is RETIRED: Weeks ended with the original game, so the file is
no longer expected to be current (the newest listed is 2026-W49). It is kept as a no-op so the numbering stays stable.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.normpath(os.path.join(HERE, ".."))
GAME = "https://momatio.com/dispersed3d"
MCP = "https://davelalande.com/mcp"
UA = "aa-skill/1 (+https://davelalande.com/skill/) play-dispersed-3d-checks/1.3.1"
ROUTE_RE = re.compile(r"\?route=([A-Za-z0-9._-]+)")
# Words that only the ORIGINAL game honored. The docs and the live agent pages must not teach them as working.
# (The 2027 hook is window.D3.state() / act() behind ?ai=1 and the tools dispersed3d_state / dispersed3d_drive: those are allowed.)
REMOVED = ["D3.ai", "dispersed3d_menu", "dispersed3d_move", "dispersed3d_pack",
           "call=1", "?challenge=", "state().commands", "seat code", "makeSeat"]
HOOK = ["?ai=1", "window.D3", "dispersed3d_state", "dispersed3d_drive"]
DOCS = ["SKILL.md", "references/ways-in.md", "references/careful-overlander.md"]

_last = [0.0]


def pace():
    wait = 0.5 - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()


def get(url):
    """(status, body bytes). A network failure is (0, b'')."""
    pace()
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception:
        return 0, b""


def get_json(url):
    s, b = get(url)
    try:
        return s, json.loads(b.decode("utf-8"))
    except ValueError:
        return s, None


def rpc(method, params=None, session=None, version=None, notify=False, rid=1):
    pace()
    payload = {"jsonrpc": "2.0", "method": method}
    if not notify:
        payload["id"] = rid
    if params is not None:
        payload["params"] = params
    headers = {"User-Agent": UA, "Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    if session:
        headers["Mcp-Session-Id"] = session
    if version:
        headers["MCP-Protocol-Version"] = version
    req = urllib.request.Request(MCP, data=json.dumps(payload).encode(), method="POST", headers=headers)
    with urllib.request.urlopen(req, timeout=45) as r:
        sid = r.headers.get("Mcp-Session-Id") or session
        text = r.read().decode("utf-8").strip()
    if not text:
        return None, sid
    if text.startswith("data:") or text.startswith("event:"):
        found = []
        for ln in text.splitlines():
            if ln.strip().startswith("data:"):
                try:
                    found.append(json.loads(ln.strip()[5:].strip()))
                except ValueError:
                    pass
        return (found[-1] if found else None), sid
    return json.loads(text), sid


def mcp_session():
    msg, sid = rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                  "clientInfo": {"name": "aa-skill-checks", "version": "1.3.1"}})
    version = ((msg or {}).get("result") or {}).get("protocolVersion") or "2025-03-26"
    rpc("notifications/initialized", session=sid, version=version, notify=True)
    return sid, version


def doc_text():
    out = {}
    for rel in DOCS:
        with open(os.path.join(SKILL, rel), encoding="utf-8") as f:
            out[rel] = f.read()
    return out


def routes():
    s, d = get_json(GAME + "/2027/routes/index.json")
    return s, ((d or {}).get("routes") or {}) if isinstance(d, dict) else {}


def c1():
    s, r = routes()
    return [] if s == 200 and len(r) >= 2 else ["routes/index.json: status %s, %d roads" % (s, len(r))]


def c2():
    # every road the docs link by ?route= is in the live list, and every live road is named in SKILL.md
    s, r = routes()
    if s != 200:
        return ["routes/index.json: status %s" % s]
    docs = doc_text()
    named = set()
    for text in docs.values():
        named.update(ROUTE_RE.findall(text))
    bad = ["docs name road %s, not in the live list" % x for x in sorted(named) if x not in r]
    bad += ["live road %s is not in SKILL.md" % x for x in sorted(r) if x not in docs["SKILL.md"]]
    return bad


def c3():
    s, r = routes()
    bad = []
    for rid in r:
        s2, b = get("%s/?route=%s" % (GAME, rid))
        t = b.decode("utf-8", "replace")
        if s2 != 200 or "/dispersed3d/2027/" not in t:
            bad.append("%s: status %s, no 2027 base" % (rid, s2))
    return bad


def c4():
    bad = []
    for rel, text in doc_text().items():
        hits = [w for w in REMOVED if w in text]
        if hits:
            bad.append("%s still teaches %s" % (rel, hits))
    return bad


def c5():
    s, b = get(GAME + "/llms.txt")
    t = b.decode("utf-8", "replace")
    if s != 200:
        return ["llms.txt status %s" % s]
    hits = [w for w in REMOVED if w in t]
    hits += ["missing %s" % w for w in HOOK if w not in t]
    return ["live llms.txt: %s" % hits] if hits else []


def c6():
    s, b = get(GAME + "/agent/")
    t = b.decode("utf-8", "replace")
    if s != 200:
        return ["/agent/ status %s" % s]
    bad = [w for w in ("makeSeat", "Make your seat", "seat message") if w in t]
    if "ai=1" not in t:
        bad.append("no ?ai=1 mention")
    if not ROUTE_RE.search(t):
        bad.append("no ?route= link on the page")
    return ["agent page: %s" % bad] if bad else []


def c7():
    s, d = get_json(GAME + "/features.json")
    fa = (d or {}).get("for_agents") or {}
    if s != 200 or not fa.get("llms_txt") or not fa.get("agent_page"):
        return ["for_agents links missing (status %s)" % s]
    text = json.dumps(fa)
    hits = [w for w in REMOVED if w in text]
    hits += ["no %s in for_agents" % w for w in ("?ai=1", "dispersed3d_drive") if w not in text]
    if not fa.get("hook"):
        hits.append("no hook block in for_agents")
    return ["features.json for_agents: %s" % hits] if hits else []


def c8():
    s, _ = get(GAME + "/2027/ping.txt")
    return [] if s == 200 else ["ping.txt status %s" % s]


def c9():
    sid, ver = mcp_session()
    msg, _ = rpc("tools/list", {}, session=sid, version=ver, rid=3)
    names = {t.get("name") for t in ((msg or {}).get("result") or {}).get("tools", [])}
    return [] if "game" in names else ["tools/list does not name the game tool"]


def c10():
    return None      # RETIRED: Weeks ended with the original game. Kept so the numbers stay stable.


CHECKS = [("c1", "2027/routes/index.json loads and lists at least two roads", c1),
          ("c2", "every ?route= id in the docs is in the live list, and every live road is in SKILL.md", c2),
          ("c3", "each road's ?route= link answers 200 with the 2027 page", c3),
          ("c4", "the docs claim none of the removed features (old D3.ai tools, seat codes, ?watch Calls, ?challenge= Weeks)", c4),
          ("c5", "the live llms.txt teaches the ?ai=1 hook and none of the removed features", c5),
          ("c6", "the live /agent/ page has no seat flow, mentions ?ai=1 and links a ?route= road", c6),
          ("c7", "features.json for_agents keeps both links and describes the ?ai=1 hook", c7),
          ("c8", "2027/ping.txt answers 200 (plays are counted)", c8),
          ("c9", "the connector's tools/list names the game tool", c9),
          ("c10", "RETIRED: the current Week's file (Weeks ended with the original game)", c10)]


def main():
    want = set(sys.argv[1:])
    passed, failed, retired = 0, [], 0
    for cid, label, fn in CHECKS:
        if want and cid not in want:
            continue
        try:
            problems = fn()
        except Exception as e:
            problems = ["%s: %s" % (type(e).__name__, e)]
        if problems is None:
            retired += 1
            print("SKIP %s  %s" % (cid, label))
        elif problems:
            failed.append(cid)
            print("FAIL %s  %s\n     %s" % (cid, label, "; ".join(problems)))
        else:
            passed += 1
            print("PASS %s  %s" % (cid, label))
    print("\n%d passed, %d failed, %d retired." % (passed, len(failed), retired))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
