#!/usr/bin/env python3
"""near_town.py - the free camps on record near a town. Read-only, Python 3.8+, standard library only.

  near_town.py "Sisters" --state OR [--limit 5] [--radius 25] [--json]

It reads the same two addresses the Field Guide's aa.py "town" command reads:
  https://davelalande.com/towns.json     (the town's point; a small place comes from towns_more.json)
  https://davelalande.com/api/near       (camps near that point, nearest first)
and keeps only the camps whose cost verdict is "free". Distances are straight-line miles.
For 25 miles it also asks https://davelalande.com/api/camps for the town: the same count as the town's page.
A null or missing field is UNRECORDED; nothing is estimated. If no free camp is on record
inside the radius, it widens once to 50 miles and gives the nearest free camp, with its miles.
A camp's permit or closed season (access_note) is printed right after its name. A camp that is closed now
is not counted and not in the list: it is named in a line of its own. So is a camp whose note says "Check first":
it counts as free on record, and it is not offered. For one of the 30 big
cities it also gives the page of free camps within 100 miles, read from davelalande.com/free-camping-near/ .
Exit code 0 = answered, 2 = town not found (ask for the state), 1 = could not read.
Makes no account and sends no personal data.
"""
import argparse
import html
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://davelalande.com"
UA = "aa-skill/1 (+https://davelalande.com/skill/) near-town/1.1.8"
TEST = {}       # --test-run puts {"X-AA-Test": "1"} here: our own checks, so that the site does not count them as people's questions
CREDIT = "Camp records: American Adventurer (davelalande.com)"
OSM = "Where a record's source names OpenStreetMap, also credit: (c) OpenStreetMap contributors (ODbL)."
WIDE = 50
SHUT = re.compile(r"^(?:closed|listed as closed|road closed|no camping)\b", re.I)
CHECK = re.compile(r"^(?:burned in \d{4}: )?check (?:first|before you go)\b", re.I)               # the land manager's record says closed with no reason, or two sources disagree
NOT_A_CAMP = re.compile(r"^(?:no camping found|not a public camp|not a camp)\b", re.I)     # the note says the place is no public camp
PACE = 0.5
_last = [0.0]


class NotFound(Exception):
    pass


class CouldNotRead(Exception):
    pass


def get(path, params=None, parse=json.loads):
    url = BASE + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    err = None
    for attempt in range(2):
        wait = PACE - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json", **TEST})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return url, parse(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err = "HTTP %s from %s" % (e.code, url)
            if e.code in (429, 500, 502, 503, 504) and attempt == 0:
                time.sleep(3)
                continue
            break
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            err = "could not read %s (%s)" % (url, e)
            if attempt == 0:
                time.sleep(3)
                continue
            break
    raise CouldNotRead("%s. Could not read; that is not the same as none." % err)


def record_date(data):
    pub = data.get("publisher") if isinstance(data, dict) else None
    if isinstance(pub, dict):
        cite = pub.get("cite", "")
        if "data built " in cite:
            return cite.split("data built ", 1)[1].split()[0]
    for k in ("updated", "generated", "data_built_at"):
        if isinstance(data, dict) and data.get(k):
            return data[k]
    return None


US_STATES = {
    "alabama": "AL", "alaska": "AK", "arizona": "AZ", "arkansas": "AR", "california": "CA", "colorado": "CO",
    "connecticut": "CT", "delaware": "DE", "florida": "FL", "georgia": "GA", "hawaii": "HI", "idaho": "ID",
    "illinois": "IL", "indiana": "IN", "iowa": "IA", "kansas": "KS", "kentucky": "KY", "louisiana": "LA",
    "maine": "ME", "maryland": "MD", "massachusetts": "MA", "michigan": "MI", "minnesota": "MN",
    "mississippi": "MS", "missouri": "MO", "montana": "MT", "nebraska": "NE", "nevada": "NV",
    "new hampshire": "NH", "new jersey": "NJ", "new mexico": "NM", "new york": "NY", "north carolina": "NC",
    "north dakota": "ND", "ohio": "OH", "oklahoma": "OK", "oregon": "OR", "pennsylvania": "PA",
    "rhode island": "RI", "south carolina": "SC", "south dakota": "SD", "tennessee": "TN", "texas": "TX",
    "utah": "UT", "vermont": "VT", "virginia": "VA", "washington": "WA", "west virginia": "WV",
    "wisconsin": "WI", "wyoming": "WY",
}
STATE_CODES = set(US_STATES.values())


def split_town_state(name):
    """'Bozeman, MT', 'Sisters OR' or 'Moab, Utah' -> ('Bozeman', 'MT'). Returns (name, None) when no state is attached."""
    name = (name or "").strip()
    if "," in name:
        town, tail = [p.strip() for p in name.rsplit(",", 1)]
        code = US_STATES.get(tail.lower()) or (tail.upper() if tail.upper() in STATE_CODES else None)
        return (town, code) if town and code else (name, None)
    words = name.split()
    for n in (2, 1):
        if len(words) > n:
            tail = " ".join(words[-n:])
            code = US_STATES.get(tail.lower()) or (tail.upper() if n == 1 and tail.upper() in STATE_CODES else None)
            if code:
                return " ".join(words[:-n]), code
    return name, None


# 12/24/2026: town names the way people say them. The same block is in near_town.py and aa.py; it follows the rule the connector uses.
EVERYDAY = {     # the Census files these under a longer official name
    ("butte silver bow", "MT"): "Butte", ("anaconda deer lodge", "MT"): "Anaconda", ("anaconda deer lodge county", "MT"): "Anaconda",
    ("nashville davidson", "TN"): "Nashville", ("lexington fayette", "KY"): "Lexington", ("louisville jefferson county", "KY"): "Louisville",
    ("augusta richmond county", "GA"): "Augusta", ("athens clarke county", "GA"): "Athens", ("macon bibb", "GA"): "Macon",
    ("macon bibb county", "GA"): "Macon", ("cusseta chattahoochee county", "GA"): "Cusseta", ("georgetown quitman county", "GA"): "Georgetown",
    ("hartsville trousdale county", "TN"): "Hartsville", ("lynchburg moore county", "TN"): "Lynchburg", ("urban honolulu", "HI"): "Honolulu",
    ("city of creede", "CO"): "Creede", ("ranson corporation", "WV"): "Ranson", ("el paso de robles paso robles", "CA"): "Paso Robles",
    ("san buenaventura ventura", "CA"): "Ventura", ("carson", "NV"): "Carson City", ("salt lake", "UT"): "Salt Lake City",
    ("boise city", "ID"): "Boise", ("village of oak creek big park", "AZ"): "Village of Oak Creek",
}


def plain(s):
    """'Saint Louis' = 'St. Louis', 'Fort Collins' = 'Ft. Collins', "Coeur d'Alene" = 'coeur dalene'; no accents, no capitals"""
    s = "".join(c for c in unicodedata.normalize("NFKD", str(s or "").lower()) if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9]+", " ", re.sub(r"['\u2019.]", "", s))
    return " ".join({"saint": "st", "mount": "mt", "fort": "ft"}.get(w, w) for w in s.split())


def towns_in(data):
    """[(lat, lon, name to print, state, people, name on file)] of a town file. Its rows may be any length; "whole" may be missing."""
    whole, out = data.get("whole") or {}, []
    for i, t in enumerate(data.get("towns") or []):
        if len(t) < 4:
            continue
        n = whole.get(str(i)) or (t[5] if len(t) > 5 and t[5] else t[2])
        n = t[2] if "/" in n and n != t[2] else n
        out.append((t[0], t[1], EVERYDAY.get((plain(n), t[3])) or EVERYDAY.get((plain(t[2]), t[3])) or n, t[3], (t[4] if len(t) > 4 else 0) or 0, t[2]))
    return out


def named(rows, name, state):
    """The rows that carry this name, best first: a town really called that comes before one whose name on file is cut to it; then the bigger."""
    want, apart = plain(name), plain(re.sub(r"['\u2019]", " ", name or ""))
    hits = [t for t in rows if (not state or t[3] == state.upper()) and (want in (plain(t[2]), plain(t[5])) or apart == plain(re.sub(r"['\u2019]", " ", t[2])))]
    real = [t for t in hits if want == plain(t[2]) or apart == plain(re.sub(r"['\u2019]", " ", t[2]))]
    return sorted(real or hits, key=lambda t: -t[4])


def look_up(name, state):
    """-> (rows, best first; the state used). Reads the site's town list, and its longer list of small places only when the first one cannot settle it."""
    url, data = get("/towns.json")
    rows = towns_in(data)
    if not state:                                     # "Bozeman, MT" or "Moab, Utah": take the state off, unless the whole text is a town's name
        town, code = split_town_state(name)
        if code and not named(rows, name, None):
            name, state = town, code
    hits = named(rows, name, state)
    if not hits or (not state and not hits[0][4]):
        url, more = get("/towns_more.json")
        near = lambda a, b: abs(a[0] - b[0]) * 69 <= 12 and abs(a[1] - b[1]) * 53 <= 12
        hits += [t for t in named(towns_in(more), name, state) if not any(o[3] == t[3] and near(o, t) for o in hits)]
    return name, hits, state


def find_town(name, state):
    name, hits, state = look_up(name, state)
    if not hits:
        raise NotFound("town not found: no town named %r%s in the town list. Ask the person for the state."
                       % (name, " in " + state.upper() if state else ""))
    return hits[0], sorted({t[3] for t in hits[1:] if t[3] != hits[0][3]})


def stay_of(slug):
    """The record's own stay limit, read from the camp record: a number of days, or a sentence with its season. None = unrecorded; "?" = could not read."""
    try:
        url, d = get("/api/camps/" + urllib.parse.quote(slug))
    except CouldNotRead:
        return "?"
    rules = (d.get("camp") or {}).get("rules") or {}
    return rules.get("stay_limit_text") or rules.get("stay_limit_days")


def city_page(name, state):
    """The city's page of free camps within 100 miles, when the site's own list has one. None = no page, or the list could not be read."""
    try:
        _, page = get("/free-camping-near/", parse=str)
    except CouldNotRead:
        return None
    for count, slug, city, says in re.findall(r'<span class="big">([\d,]+)</span><div><a href="/free-camping-near/([a-z0-9-]+)/">Free camping near ([^<]+)</a><small>(.*?)</small>', page):
        if html.unescape(city).strip().lower() == ("%s, %s" % (name, state)).lower():
            return {"url": "%s/free-camping-near/%s/" % (BASE, slug), "free_camps_within_100_miles": int(count.replace(",", "")),
                    "says": html.unescape(says).replace(" \u00b7", ",")}
    return None


def trim(c):
    stay = stay_of(c["slug"]) if c.get("slug") else None
    if stay == "?":
        stay_text, stay = "could not read the record", None
    else:
        stay_text = stay.rstrip(".") if isinstance(stay, str) else ("%s days" % stay) if stay is not None else "unrecorded"
    return {
        "name": c.get("name"),
        "slug": c.get("slug"),
        "state": c.get("state"),
        "miles": c.get("miles"),
        "cost": c.get("cost"),
        "cost_evidence": c.get("cost_evidence"),
        "access_note": c.get("access_note"),
        "land_manager": c.get("land_manager") or None,
        "camp_type": c.get("camp_type"),
        "water": c.get("water"),
        "site_details": c.get("site_details") or None,
        "stay_limit_days": stay,
        "stay_limit": stay_text,
        "road_dates": c.get("road_dates"),
        "record_url": c.get("url"),
    }


def shut(c):
    """True when the record says closed, the camp is in its closed season today (the API marks it), or its own note says it is closed or allows no camping."""
    note = c.get("access_note") or ""
    return c.get("cost") == "closed" or bool(c.get("in_closed_season")) or (bool(SHUT.search(note)) and "; not closed on" not in note)


def near(lat, lon, radius):
    """-> (url, the API's answer, the free camps nearest first, the camps that are closed). A camp across the Grand Canyon, Lake Mead, Lake Powell or Hells Canyon is in neither list: near in a line, a far longer drive."""
    url, data = get("/api/near", {"lat": lat, "lon": lon, "radius": radius, "limit": 100})
    rows = [c for c in data.get("camps", []) if c.get("cost") in ("free", "closed") and not c.get("across_the_canyon") and not NOT_A_CAMP.search(c.get("access_note") or "")]
    closed = [c for c in rows if shut(c)]
    if (data.get("left_out") or {}).get("closed"):        # the API leaves closed camps out of its list and says how many; it lists them when asked
        try:
            more = get("/api/camps", {"cost": "closed", "lat": lat, "lon": lon, "radius": radius, "limit": 100})[1].get("camps") or []
            closed += [c for c in more if c.get("slug") not in {x.get("slug") for x in closed} and not c.get("across_the_canyon")]
        except CouldNotRead:
            pass
    return url, data, [c for c in rows if not shut(c)], closed


def across(data):
    """the free camps on the far side of a canyon or a long lake -> (how many, the names of the waters)"""
    rows = [c for c in data.get("camps", []) if c.get("across_the_canyon") and c.get("cost") == "free"]
    return len(rows), sorted({c.get("across") or "the canyon" for c in rows})


def town_answer(name, state, lat, lon):
    """The site's own answer for a town (the same count as its page) -> (url, answer), or (None, None) when it does not match this town."""
    try:
        url, d = get("/api/camps", {"q": "%s, %s" % (name, state), "limit": 100})
    except CouldNotRead:
        return None, None
    f = d.get("focus") or {}
    same = d.get("matched") == "town" and isinstance(d.get("total"), int) and abs((f.get("lat") or 0) - lat) < 0.001 and abs((f.get("lon") or 0) - lon) < 0.001
    return (url, d) if same else (None, None)


def answer(name, state, radius, limit):
    (lat, lon, tname, tstate, *_), others = find_town(name, state)
    url, data, free, closed = near(lat, lon, radius)
    least, how = len(data.get("camps", [])) >= 100, None
    count = len(free)
    town_url, t = town_answer(tname, tstate, lat, lon) if float(radius) == 25 else (None, None)
    if t:                                                 # the whole count, and how you get there, as on the town's page
        rows = t.get("camps") or []
        url, free, least = town_url, [c for c in rows if c.get("cost") == "free" and not shut(c)], False
        out_now = sum(1 for c in rows if shut(c))
        count, how = t["total"] - out_now, None if out_now else (t.get("how_you_get_there") or {}).get("in_words")
    doubt, free = [c for c in free if CHECK.search(c.get("access_note") or "")], [c for c in free if not CHECK.search(c.get("access_note") or "")]
    brief = lambda rows: [{"name": c.get("name"), "slug": c.get("slug"), "miles": c.get("miles"), "access_note": c.get("access_note"), "record_url": c.get("url")} for c in rows[:limit]]
    out = {
        "request_url": url,
        "source": "American Adventurer records (davelalande.com); the record's own source is named inside",
        "record_date": record_date(data),
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "credit": CREDIT,
        "osm_note": OSM,
        "distance_unit": "straight-line miles",
        "unrecorded_rule": "A null or missing field is UNRECORDED. Do not estimate it.",
        "town": {"name": tname, "state": tstate, "lat": lat, "lon": lon, "source": "davelalande.com/towns.json"},
        "town_also_in_states": others,
        "town_page": t.get("town_page") if t else None,
        "city_page": city_page(tname, tstate),
        "radius_miles": float(radius),
        "free_count": count,
        "free_count_is_minimum": least,
        "free_count_note": ("the town page's own count" if t else "counted among the nearest 100 camps the API returned (any cost), so a busy area may hold more"
                            if least else "counted among all camps the API returned inside the radius"),
        "how_you_get_there": how,
        "road_listed_closed": (t or data).get("road_listed_closed") or None,
        "camps": [trim(c) for c in free[:limit]],
        "closed_now_count": len(closed),
        "closed_now": brief(closed),
        "check_first_count": len(doubt),
        "check_first": brief(doubt),
        "across_the_canyon": across(data)[0],
        "across": across(data)[1],
        "zero_result": None,
    }
    if not free:
        url2, data2, free2, _ = near(lat, lon, WIDE)
        free2 = [c for c in free2 if not CHECK.search(c.get("access_note") or "")]
        out["across_the_canyon"], out["across"] = across(data2)
        far = (t or {}).get("nearest_camp") if not free2 and not doubt else None      # past 50 miles the town's own answer knows the nearest one
        if isinstance(far, dict) and far.get("slug"):
            try:
                far = dict(get("/api/camps/" + far["slug"])[1].get("camp") or {}, miles=far.get("miles"))
            except CouldNotRead:
                far = None
        out["zero_result"] = {
            "said": ("Every free camp on record within %g miles of %s, %s needs a call first." if doubt else "No free camps on record within %g miles of %s, %s.") % (radius, tname, tstate),
            "widened_radius_miles": WIDE,
            "request_url": url2,
            "nearest_free_camp": trim(free2[0]) if free2 else trim(far) if isinstance(far, dict) and far.get("slug") and far.get("cost") == "free" else None,
        }
    return out


def line(c):
    note = (c.get("access_note") or "").split(" Source, read ")[0].rstrip(".")
    bits = [c["name"] + (" (%s)" % note if note else ""), "%s mi" % c["miles"] if c["miles"] is not None else "miles unrecorded",
            c["land_manager"] or "manager unrecorded"]
    if c["water"]:
        bits.append("water: %s" % (c["water"] if isinstance(c["water"], str) else json.dumps(c["water"])))
    bits.append("stay limit: %s" % c["stay_limit"])
    return ", ".join(bits) + ". " + (c["road_dates"] + " " if c.get("road_dates") else "") + (c["record_url"] or "record link unrecorded")


def said(rows):
    return "; ".join("%s, %s mi (%s)" % (c["name"], c["miles"], (c["access_note"] or "listed as closed").split(" Source, read ")[0].rstrip(".")) for c in rows)


def text(o):
    t = o["town"]
    out = []
    if o["camps"]:
        out.append("%s%d free camp%s on record within %g miles of %s, %s.%s %s:"
                   % ("At least " if o["free_count_is_minimum"] else "", o["free_count"], " is" if o["free_count"] == 1 else "s are", o["radius_miles"], t["name"], t["state"],
                      " " + o["how_you_get_there"] if o["how_you_get_there"] else "",
                      "%s%s The first %d" % (o["road_listed_closed"]["in_words"], " They come after the others." if o["road_listed_closed"]["count"] < o["free_count"] else "", len(o["camps"])) if o["road_listed_closed"] else "The %d nearest" % len(o["camps"])))
        out += ["%d. %s" % (i, line(c)) for i, c in enumerate(o["camps"], 1)]
        out.append("Each is free on its record's evidence. Miles are straight-line, not drive miles.")
    else:
        z = o["zero_result"]
        out.append(z["said"])
        c = z["nearest_free_camp"]
        out.append(("Nearest free camp on record (%s %d miles): " % ("within" if c["miles"] is not None and c["miles"] <= WIDE else "none within", WIDE) + line(c)) if c
                   else "None within %d miles either." % WIDE)
    if o["across_the_canyon"]:
        k = o["across_the_canyon"]
        out.append("%d free camp%s across %s %s a far longer drive, so %s not counted here." % (k, "" if k == 1 else "s", " or ".join(o["across"]), "is" if k == 1 else "are", "it is" if k == 1 else "they are"))
    if o["town_also_in_states"]:
        out.insert(0, "Assumed %s, %s. There is also one in %s: add the state if you meant another." % (t["name"], t["state"], ", ".join(o["town_also_in_states"])))
    if o["closed_now"]:
        out.append("Closed by the record, so not counted above (%d): %s." % (o["closed_now_count"], said(o["closed_now"])))
    if o["check_first"]:
        out.append("Free on record but not offered, call the ranger station first (%d): %s." % (o["check_first_count"], said(o["check_first"])))
    if o["town_page"]:
        out.append("The %s page: %s" % (t["name"], o["town_page"]))
    if o["city_page"]:
        p = o["city_page"]
        out.append("Free camps within 100 miles of %s: %d (%s). %s" % (t["name"], p["free_camps_within_100_miles"], p["says"], p["url"]))
    out.append("Record date: %s. Source: %s" % (o["record_date"] or "unrecorded", o["source"]))
    out.append(o["credit"])
    return "\n".join(out)


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Free camps on record near a town (read-only).")
    p.add_argument("town")
    p.add_argument("--state", help="two-letter state, e.g. OR")
    p.add_argument("--limit", type=int, default=5)
    p.add_argument("--radius", type=float, default=25)
    p.add_argument("--json", action="store_true", help="print the JSON envelope instead of plain text")
    p.add_argument("--test-run", action="store_true", help="for our own checks: marks the calls as tests, so that they are not counted as people's questions")
    a = p.parse_args(argv)
    if a.test_run:
        TEST["X-AA-Test"] = "1"
    try:
        o = answer(a.town, a.state, a.radius, max(1, a.limit))
    except NotFound as e:
        print("ERROR: " + str(e), file=sys.stderr)
        sys.exit(2)
    except CouldNotRead as e:
        print("ERROR: " + str(e), file=sys.stderr)
        sys.exit(1)
    print(json.dumps(o, indent=2, ensure_ascii=False) if a.json else text(o))


if __name__ == "__main__":
    main()
