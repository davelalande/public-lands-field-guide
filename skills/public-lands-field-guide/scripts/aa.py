#!/usr/bin/env python3
"""aa.py - read-only calls to the American Adventurer keyless API and its MCP connector.

Python standard library only. Makes HTTPS GET requests to https://davelalande.com
and HTTPS POST requests to https://davelalande.com/mcp (JSON-RPC tools/call, no key).
Sends no personal data: neither one needs any.

Every output keeps what you must show a reader: the record url, the source, and
the record date, where the call returns them. The data is printed as it was sent,
inside a small envelope.

  aa.py root
  aa.py find "hyalite" [--state MT] [--cost free|fee] [--water] [--forest ORGCODE]
                       [--rules] [--open YYYY-MM-DD|today] [--limit 10]
  aa.py camp SLUG [--date YYYY-MM-DD]
  aa.py near LAT LON [--radius 25] [--cost free|fee] [--limit 10]
  aa.py poi LAT LON CATEGORY [--radius 25]      (fuel, grocery, potable_water, dump_station, coffee, ...)
  aa.py town "Bozeman" [--state MT] [--radius 25] [--limit 5]   (free camps near a town, or near one of our 50 camping spots: "Monture Creek" --state MT)
  aa.py forest "gallatin"                       (search; or give a slug for the record)
  aa.py land "adirondack"                       (named state lands that are not national forests)
  aa.py weather LAT LON                         (National Weather Service forecast, via the API)
  aa.py fire LAT LON                            (wildfire reports near a point, via the API)
  aa.py trip-check --start YYYY-MM-DD [--forest SLUG] [--camp SLUG] [--nights N]
                   [--rig truck|van|custom] [--tank-gal N] [--water-gal N]
                   [--pump-paved-mi N] [--pump-unpaved-mi N]
  aa.py rig WATER_GAL GAS_GAL PEOPLE [--nights N] [--mpg N] [--water-gal-per-person-per-day N]
  aa.py orders FOREST
  aa.py road SLUG RIG [--date YYYY-MM-DD]       (RIG: car, SUV, high-clearance, van, truck, motor home, or "24 ft trailer")
  aa.py land-at LAT LON                         (national forests and BLM land)
  aa.py changes CAMP [CAMP ...] --since YYYY-MM-DD   (one to three camps)
  aa.py coverage [--job WORD]
  aa.py city ["Denver"] [--state CO]            (is there a page for free camps within 100 miles of a big city?)
  aa.py routes [WORD]                           (Dave's 34 real trips; WORD is a town or a state in the trip's name)
  aa.py numbers [WORD]                          (figures to quote, each with its day and its link)

Add --summary BEFORE the command (aa.py --summary camp SLUG) for a short plain-text
summary instead of JSON. --test-run, also before the command, is for our own checks: it marks the calls as tests.
All distances are straight-line miles. A null or missing field means UNRECORDED.
"""
import argparse
import csv
import html
import io
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://davelalande.com"
MCP = BASE + "/mcp"
UA = "aa-skill/1 (+https://davelalande.com/skill/)"
TEST = {}       # --test-run puts {"X-AA-Test": "1"} here: our own checks, so that the site does not count them as people's questions
CREDIT = "Camp records: American Adventurer (davelalande.com)"
OSM = "Where a record's source names OpenStreetMap, also credit: (c) OpenStreetMap contributors (ODbL)."
PACE = 0.5  # seconds between calls: the site asks for about two requests a second
_last = [0.0]
_mcp_session = [None]   # Mcp-Session-Id, sent back only after the server returns one
_mcp_version = [None]   # protocol version the server agreed to at initialize
_mcp_ready = [False]
_rpc_id = [0]


def _pace():
    wait = PACE - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()


def get(path, params=None, parse=json.loads):
    """GET one API address. Returns (url, parsed_json). Retries once on 429/5xx."""
    url = BASE + path
    if params:
        clean = {k: v for k, v in params.items() if v not in (None, "", False)}
        if clean:
            url += "?" + urllib.parse.urlencode(clean)
    last_err = None
    for attempt in range(2):
        _pace()
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json", **TEST})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return url, parse(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            last_err = "HTTP %s from %s" % (e.code, url)
            if e.code in (429, 500, 502, 503, 504) and attempt == 0:
                time.sleep(3)
                continue
            break
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            last_err = "could not read %s (%s)" % (url, e)
            if attempt == 0:
                time.sleep(3)
                continue
            break
    # A failed read is "could not read", never "none".
    sys.exit("ERROR: " + str(last_err) + ". Could not read; that is not the same as none.")


def _words(markup):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup))).strip()


def _need(rows, what):
    """A page this script can no longer read is a failed read, never an empty list."""
    if not rows:
        raise ValueError("the %s page has changed and this script cannot read it" % what)
    return rows


def city_pages(page):
    rows = [{"city": _words(n), "url": "%s/free-camping-near/%s/" % (BASE, slug), "free_camps_within_100_miles": int(k.replace(",", "")), "says": _words(s)}
            for k, slug, n, s in re.findall(r'<span class="big">([\d,]+)</span><div><a href="/free-camping-near/([a-z0-9-]+)/">Free camping near ([^<]+)</a><small>(.*?)</small>', page)]
    m = re.search(r"Records read ([A-Z][a-z]+ \d{1,2}, \d{4})", _words(page))
    return {"type": "pages", "updated": time.strftime("%Y-%m-%d", time.strptime(m.group(1), "%B %d, %Y")) if m else None, "rows": _need(rows, "big city")}


def route_pages(page):
    rows = [{"trip": _words(n), "when": _words(w), "url": "%s/daves-routes/%s/" % (BASE, slug), "dave_wrote": _words(q)}
            for slug, n, w, q in re.findall(r'<a class="t" href="/daves-routes/([a-z0-9-]+)/">.*?<b>(.*?)</b><i>(.*?)</i><q>(.*?)</q>', page, re.S)]
    return {"type": "pages", "rows": _need(rows, "routes"),
            "note": "Real nights from 2017 to 2020. The camp, the road and the rules may have changed: open each camp's record today."}


def number_rows(text):
    rows = [{"key": r[0], "what_is_counted": r[2], "number": r[3], "unit": r[4], "out_of": r[5] or None, "percent": r[6] or None, "read_on": r[7], "source": r[8], "url": r[9]}
            for r in list(csv.reader(io.StringIO(text)))[1:] if len(r) >= 10]
    _need(rows, "numbers")
    return {"type": "pages", "updated": max(r["read_on"] for r in rows), "rows": rows,
            "note": "Counts of the records we hold, not of every free place to camp. Quote a number with its day and its link."}


def keep_words(data, word, *fields):
    """Keep the rows that hold every word asked for."""
    want = (word or "").lower().replace(",", " ").split()
    data["total"] = len(data["rows"])
    data["rows"] = [r for r in data["rows"] if all(re.search(r"\b" + re.escape(w) + r"\b", " ".join(str(r[f]) for f in fields).lower()) for w in want)]
    if want and not data["rows"]:
        data["said"] = "None of the %d on the list match %r." % (data["total"], word.strip())


def _parse_mcp(raw, content_type, want_id):
    """One JSON-RPC message from a JSON body or a text/event-stream body."""
    text = raw.decode("utf-8").strip()
    if not text:
        return None
    ct = (content_type or "").lower()
    streamed = "text/event-stream" in ct or text.startswith("data:") or text.startswith("event:")
    if not streamed:
        return json.loads(text)
    found = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("data:"):
            continue
        chunk = line[5:].strip()
        if not chunk or chunk == "[DONE]":
            continue
        try:
            found.append(json.loads(chunk))
        except ValueError:
            continue
    if want_id is not None:
        for item in found:
            if isinstance(item, dict) and item.get("id") == want_id:
                return item
    for item in reversed(found):
        if isinstance(item, dict) and ("result" in item or "error" in item):
            return item
    if found:
        return found[-1]
    raise ValueError("event-stream had no JSON data")


def _mcp_post(method, params=None, notify=False):
    """One POST to the connector. Returns the JSON-RPC message, or None for an empty reply."""
    _rpc_id[0] += 1
    payload = {"jsonrpc": "2.0", "method": method}
    want_id = None
    if not notify:
        want_id = _rpc_id[0]
        payload["id"] = want_id
    if params is not None:
        payload["params"] = params
    body = json.dumps(payload).encode("utf-8")
    last_err = None
    for attempt in range(2):
        _pace()
        headers = {
            "User-Agent": UA,
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            **TEST,
        }
        if _mcp_session[0]:
            headers["Mcp-Session-Id"] = _mcp_session[0]
        if _mcp_version[0]:
            headers["MCP-Protocol-Version"] = _mcp_version[0]
        req = urllib.request.Request(MCP, data=body, method="POST", headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=45) as r:
                sid = r.headers.get("Mcp-Session-Id")
                if sid:
                    _mcp_session[0] = sid
                return _parse_mcp(r.read(), r.headers.get("Content-Type"), want_id)
        except urllib.error.HTTPError as e:
            detail = ""
            try:
                detail = e.read().decode("utf-8", "replace")[:300]
            except Exception:
                pass
            last_err = "HTTP %s from %s %s" % (e.code, MCP, detail)
            if e.code in (429, 500, 502, 503, 504) and attempt == 0:
                time.sleep(3)
                continue
            break
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            last_err = "could not read %s (%s)" % (MCP, e)
            if attempt == 0:
                time.sleep(3)
                continue
            break
    sys.exit("ERROR: " + str(last_err) + ". Could not read; that is not the same as none.")


def _mcp_ready_session():
    if _mcp_ready[0]:
        return
    msg = _mcp_post("initialize", {
        "protocolVersion": "2025-03-26",
        "capabilities": {},
        "clientInfo": {"name": "aa-skill", "version": "1.7.19"},
    })
    if not isinstance(msg, dict) or msg.get("error") or "result" not in msg:
        detail = msg.get("error") if isinstance(msg, dict) else msg
        sys.exit("ERROR: connector initialize failed (%s). Could not read; that is not the same as none." % detail)
    agreed = (msg.get("result") or {}).get("protocolVersion") or "2025-03-26"
    _mcp_version[0] = agreed
    note = _mcp_post("notifications/initialized", notify=True)
    if isinstance(note, dict) and note.get("error"):
        sys.exit("ERROR: connector initialize failed (%s). Could not read; that is not the same as none." % note.get("error"))
    _mcp_ready[0] = True


def _mcp_object(result):
    """The tool's object: structuredContent, or JSON parsed from the text content."""
    if not isinstance(result, dict):
        sys.exit("ERROR: the connector returned no result. Could not read; that is not the same as none.")
    if result.get("isError"):
        text = ""
        for item in result.get("content") or []:
            if isinstance(item, dict) and item.get("text"):
                text = item["text"]
                break
        sys.exit("ERROR: the connector could not answer (%s). Could not read; that is not the same as none." % (text[:300] or "isError"))
    data = result.get("structuredContent")
    if isinstance(data, dict):
        return data
    text = ""
    for item in result.get("content") or []:
        if isinstance(item, dict) and item.get("type") == "text" and item.get("text"):
            text = item["text"]
            break
    if not text:
        sys.exit("ERROR: the connector returned nothing we could read. Could not read; that is not the same as none.")
    try:
        parsed = json.loads(text)
    except ValueError:
        parsed = {"text": text}
    if not isinstance(parsed, dict):
        parsed = {"data": parsed}
    return parsed


def mcp_call(name, arguments):
    """Call one connector tool. Returns (url, object). Argument names are the tool's own."""
    _mcp_ready_session()
    msg = _mcp_post("tools/call", {"name": name, "arguments": arguments or {}})
    if not isinstance(msg, dict) or msg.get("error") or "result" not in msg:
        detail = msg.get("error") if isinstance(msg, dict) else msg
        sys.exit("ERROR: %s. Could not read; that is not the same as none." % detail)
    return MCP, _mcp_object(msg["result"])


def _filled(value):
    return value.strip() if isinstance(value, str) and value.strip() else None


def _http_url(value):
    text = _filled(value)
    return text if text and text.startswith("http") else None


def tool_record_url(data, fallback):
    """A record url the tool itself returned, or the connector address."""
    found = _http_url(data.get("camp_record"))
    if found:
        return found
    recs = data.get("records")
    if isinstance(recs, list) and recs and isinstance(recs[0], dict):
        found = _http_url(recs[0].get("url"))
        if found:
            return found
    place = data.get("place")
    if isinstance(place, dict):
        found = _http_url(place.get("page"))
        if found:
            return found
    src = data.get("source")
    if isinstance(src, dict):
        for key in ("file", "page", "record"):
            found = _http_url(src.get(key))
            if found:
                return found
    found = _http_url(data.get("alerts_page"))
    if found:
        return found
    office = data.get("office")
    if isinstance(office, dict):
        found = _http_url(office.get("page"))
        if found:
            return found
    return fallback


def tool_source(data):
    """The source line the tool itself returned, or None when it named none."""
    src = data.get("source")
    if isinstance(src, str):
        return _filled(src)
    if isinstance(src, dict):
        bits = []
        for key in ("file", "page", "record"):
            text = _filled(src.get(key))
            if text:
                bits.append(text)
        if bits:
            return "; ".join(bits)
    land = data.get("land")
    if isinstance(land, dict):
        text = _filled(land.get("source"))
        if text:
            return text
    by = data.get("brought_to_you_by")
    if isinstance(by, dict):
        return _filled(by.get("source_line"))
    return None


def tool_record_date(data):
    """The record date the tool itself returned, or None when it named none."""
    recs = data.get("records")
    if isinstance(recs, list) and recs and isinstance(recs[0], dict):
        found = _filled(recs[0].get("record_date"))
        if found:
            return found
    by = data.get("brought_to_you_by")
    if isinstance(by, dict):
        m = re.search(r"data built (\S+)", by.get("source_line") or "")
        if m:
            return m.group(1)
    found = _filled(data.get("as_of"))
    if found:
        return found
    cov = data.get("coverage")
    if isinstance(cov, dict):
        found = _filled(cov.get("as_of"))
        if found:
            return found
    office = data.get("office")
    if isinstance(office, dict):
        found = _filled(office.get("read_at"))
        if found:
            return found
    found = _filled(data.get("read_at"))       # posted_orders (11/22 on): the alerts page read time sits at the top level
    if found:
        return found
    land = data.get("land")
    if isinstance(land, dict):
        found = _filled(land.get("source_date"))
        if found:
            return found
    found = _filled(data.get("last_good_read"))
    if found:
        return found
    forecast = data.get("forecast")
    if isinstance(forecast, dict):
        return _filled(forecast.get("fetched_at"))
    return None


def present(pairs):
    """Drop arguments the person did not give. Never send a key the tool was not given."""
    out = {}
    for key, value in pairs:
        if value is None or value == "":
            continue
        out[key] = value
    return out


def record_date(data):
    """The record date the API states: 'data built ...' in its cite line, or its own date field."""
    pub = data.get("publisher") if isinstance(data, dict) else None
    if isinstance(pub, dict):
        m = re.search(r"data built (\S+)", pub.get("cite", ""))
        if m:
            return m.group(1)
    for k in ("updated", "generated", "data_built_at", "record_date"):
        if isinstance(data, dict) and data.get(k):
            return data[k]
    src = data.get("source") if isinstance(data, dict) else None
    if isinstance(src, dict) and src.get("newest_record_date"):     # /api/water (11/17): the newest record date in the answer
        return src["newest_record_date"]
    return None


def envelope(url, data, source=None):
    d = dict(data) if isinstance(data, dict) else {"data": data}
    d.pop("publisher", None)  # replaced by the credit line below
    src = source or (data.get("source") if isinstance(data, dict) and isinstance(data.get("source"), str) else None)
    return {
        "request_url": url,
        "source": src or "American Adventurer records (davelalande.com); the record's own source is named inside",
        "record_date": record_date(data),
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "credit": CREDIT,
        "osm_note": OSM,
        "distance_unit": "straight-line miles",
        "unrecorded_rule": "A null or missing field is UNRECORDED. Do not estimate it.",
        "data": d,
    }


def fmt_camp(c):
    bits = [c.get("name", "?"), "(%s)" % c.get("state", "?"), c.get("cost", "unrecorded cost"),
            c.get("land_manager") or "manager unrecorded"]
    if c.get("miles") is not None:
        bits.append("%s mi straight-line" % c["miles"])
    r = c.get("rules") or {}
    if r.get("stay_limit_days") is not None:
        bits.append("stay limit %s days" % r["stay_limit_days"])
    elif r.get("stay_limit_status"):
        bits.append("stay limit: %s" % r["stay_limit_status"])
    else:
        bits.append("stay limit unrecorded")
    bits.append("water on record" if c.get("water") else "no water recorded")
    if c.get("road_listed_closed") and c.get("road_dates"):  # outside the dates the Forest Service lists for the road: the sentence as it was sent
        bits.append(c["road_dates"].rstrip("."))
    if c.get("across_the_canyon"):                           # near in a line, a far longer drive: never the nearest
        bits.insert(1, "ACROSS %s, A FAR LONGER DRIVE, NEVER THE NEAREST" % str(c.get("across") or "THE CANYON").upper())
    if c.get("access_note"):                                 # a permit it needs, or a season when the public is shut out: right after the name
        said = c["access_note"].split(" Source, read ")[0]
        none = re.search(r"^(?:no camping found|not a public camp|not a camp)\b", said, re.I)
        now = re.search(r"^(?:closed|listed as closed|road closed|no camping)\b|\bcloses (?:this area|the land)\b", said, re.I) and "; not closed on" not in said
        ask = re.search(r"^check (?:first|before you go)\b", said, re.I)
        bits.insert(1, ("NOT A PUBLIC CAMP, DO NOT OFFER: " if none else "CLOSED BY THE RECORD, DO NOT OFFER: " if now else "CALL FIRST, DO NOT OFFER AS THE PICK: " if ask else "PERMIT OR CLOSED SEASON: ") + said)
    return " | ".join(str(b) for b in bits) + "\n    url: " + str(c.get("url"))


def fmt_hospital(h):
    """name, town, miles, phone. A number that is missing is said to be missing."""
    return "%s | %s mi straight-line | phone %s" % (", ".join(str(h[k]) for k in ("name", "town", "state") if h.get(k)), h.get("miles", "?"), h.get("phone") or "not on record, never guess one")


def summarize(env):
    d = env["data"]
    out = []
    if isinstance(d.get("camp"), dict) and "cost" in d["camp"]:          # a camp record; the road answer names its camp too, and has its own summary
        out.append(fmt_camp(d["camp"]))
        s = d["camp"].get("season")
        if s:
            out.append("  season on %s: %s. %s" % (s.get("state_on"), s.get("state"), s.get("why")))
        else:
            out.append("  season: unrecorded")
        fs = d["camp"].get("food_storage")
        if isinstance(fs, dict) and fs.get("text"):              # a bear food storage order over this camp, or none found (never an all-clear)
            out.append("  food and bears: " + fs["text"])
        if d["camp"].get("hospital"):
            out.append("  if somebody is hurt, call 911 first. Nearest hospital, call ahead: " + fmt_hospital(d["camp"]["hospital"]))
            if d["camp"].get("next_hospital"):              # only one of the two maps shows the first
                out.append("  next hospital: " + fmt_hospital(d["camp"]["next_hospital"]))
            if d["camp"].get("clinic"):
                k = d["camp"]["clinic"]
                out.append("  a clinic is nearer, it is not a hospital: %s | %s mi straight-line | check its days and hours first" % (k.get("name", "?"), k.get("miles", "?")))
    elif "camps" in d:
        if isinstance(d.get("town"), dict) and d["town"].get("page"):      # one of our 50 camping spots: its own sentence first, it can hold a closing
            out.append("%s%s" % (d["town"]["say"] + " " if d["town"].get("say") else "", d["town"]["page"]))
        out.append("%s camps match (showing %d)" % (d.get("total", "?"), len(d["camps"])))
        out += ["  " + fmt_camp(c) for c in d["camps"]]
    elif "forests" in d:
        for f in d["forests"]:
            out.append("%s | states %s | %s camps | %s" % (f["name"], f.get("states"), f.get("camp_count"), f.get("url")))
    elif "alerts_page" in d:                                 # posted orders: "forest" here is a name, not a forest object
        out.append(d["summary"] if isinstance(d.get("summary"), str) else "%s: %s" % (d.get("forest"), d.get("status")))
        for o in (d.get("orders") or [])[:8]:
            out.append("  %s | %s | from %s" % (o.get("title"), o.get("kind"), o.get("start_as_posted")))
        out.append("  read: %s | alerts page: %s" % (d.get("read_at"), d.get("alerts_page")))
    elif isinstance(d.get("forest"), dict):
        f = d["forest"]
        out.append("%s | %s camps | %s free | url: %s" % (f["name"], f.get("camps_in_corpus"), f.get("camps_free"), f.get("url")))
    elif "lands" in d:
        for l in d["lands"]:
            out.append("%s | %s | %s" % (l.get("name"), l.get("kind"), l.get("url")))
    elif "periods" in d:
        out.append("Forecast near %s (NWS)" % d.get("nearest"))
        for p in d["periods"][:6]:
            out.append("  %s: %s F, %s, wind %s" % (p["name"], p["temp"], p["short"], p["wind"]))
        out.append("  Only plan spring, summer and fall trips. A snow forecast means not this trip.")
    elif "fires" in d:
        out.append("%s wildfire reports, %s planned burns. Reports only: not perimeters, closures or restrictions." % (d.get("fire_count"), d.get("rx_count")))
        for f in d["fires"][:5]:
            out.append("  %s | %s acres | %s mi %s%s" % (f["name"], f["acres"], f["mi"], f["dir"], " | planned burn" if f.get("rx") else ""))
    elif d.get("type") == "poi" and d.get("category") == "hospital":
        out.append(d.get("note") or "Call 911 first.")
        out += ["  " + fmt_hospital(h) for h in d.get("poi") or []] or ["  no hospital in this answer"]
    elif d.get("type") == "poi":
        out.append("%s %s points within %s mi (a floor, never a survey)" % (d.get("total"), d.get("category"), d.get("radius_miles")))
    elif d.get("type") == "pages":
        out.append(d.get("said") or "%d of %d" % (len(d["rows"]), d["total"]))
        out += ["  " + " | ".join(str(v) for v in r.values() if v is not None) for r in d["rows"][:40]]
        if d.get("note"):
            out.append("  " + d["note"])
    elif isinstance(d.get("summary"), str):
        warned = [r for r in d.get("records") or [] if isinstance(r, dict) and r.get("warning")]
        for r in sorted(warned, key=lambda r: not r.get("warning_is_about_safety")):      # a danger is said before anything nice about the place
            out.append("%s %s: %s" % ("SAFETY WARNING, SAY THIS FIRST," if r.get("warning_is_about_safety") else "note on the record of", r.get("name", "?"), r.get("warning_to_say") or r["warning"]))
        out.append(d["summary"])
    else:
        out.append(json.dumps(d)[:400])
    shown_date = env["record_date"] if env.get("record_date") else "UNRECORDED"
    out.append("record: %s" % env.get("request_url"))      # every summary names the exact record it came from
    out.append("source: %s | record date: %s | fetched: %s" % (env["source"], shown_date, env["fetched_at"]))
    out.append(env["credit"] + ". " + env["osm_note"])
    return "\n".join(out)


def keep_cost(data, cost, limit, call="/api/near"):
    """/api/near ignores a cost filter (checked 2026-11-11), so filter here and say so."""
    camps = data.get("camps", [])
    if cost and not call:                                    # a town's answer holds free camps only, and its total counts them all
        camps = [c for c in camps if c.get("cost") == cost]
        data["filtered_here"] = "The free camps of the town's own answer, closest first; the total is the count on the town's page."
    elif cost:
        camps = [c for c in camps if c.get("cost") == cost]
        data["filtered_here"] = "Kept only camps whose cost verdict is %r, from the nearest %d returned by /api/near; the API's own total counts all costs." % (cost, len(data.get("camps", [])))
    data["camps"] = camps[:limit]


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


PLACES = [(36.7147, -112.2166, "Jacob Lake", "AZ", {"page": BASE + "/near/jacob-lake-az/"})]      # a page of ours, and in no town list


def spots_named(name):
    """Places of our own pages that are no towns: the 50 camping spots of /near-camp/ and PLACES. Read only when no town has the name. -> rows like the town list's, with the page and what it says at the end"""
    try:
        listed = get("/near-camp/spots.json")[1].get("spots") or []
    except SystemExit:                                # the town answer must not hang on this list
        listed = []
    rows = PLACES + [(s["lat"], s["lon"], s["name"], s["slug"][-2:].upper(), {"page": s["url"], "say": s.get("say")}) for s in listed if s.get("name") and s.get("slug") and s.get("url") and isinstance(s.get("lat"), (int, float)) and isinstance(s.get("lon"), (int, float))]
    return [(r[0], r[1], r[2], r[3], 0, r[2], r[4]) for r in rows if plain(r[2]) == plain(name)]


def find_town(name, state):
    name, hits, state = look_up(name, state)
    if not hits:
        ours = spots_named(name)
        hits = [t for t in ours if state and t[3] == state.upper()]
        if ours and not hits:                         # there is more than one Silver Creek: never taken without its state
            sys.exit("ERROR: no town named %r%s in the town list. We have a page for %s: send that state if it is the one meant." % (name, " in " + state.upper() if state else "", " and ".join("%s, %s" % (t[2], t[3]) for t in ours)))
    if not hits:
        sys.exit("ERROR: no town named %r%s in the town list. Try find, or near with coordinates." % (name, " in " + state.upper() if state else ""))
    return hits[0], sorted({t[3] for t in hits[1:] if t[3] != hits[0][3]})


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Read-only calls to the American Adventurer API and its MCP connector.")
    p.add_argument("--summary", action="store_true", help="short plain-text summary instead of JSON")
    p.add_argument("--test-run", action="store_true", help="for our own checks: marks the calls as tests, so that they are not counted as people's questions")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("root")
    s = sub.add_parser("find"); s.add_argument("q"); s.add_argument("--state"); s.add_argument("--cost", choices=["free", "fee", "unpriced", "license", "closed"])
    s.add_argument("--water", action="store_true"); s.add_argument("--forest"); s.add_argument("--rules", action="store_true")
    s.add_argument("--open", dest="open_"); s.add_argument("--limit", type=int, default=10)
    s = sub.add_parser("camp"); s.add_argument("slug"); s.add_argument("--date")
    s = sub.add_parser("near"); s.add_argument("lat"); s.add_argument("lon"); s.add_argument("--radius", default="25")
    s.add_argument("--cost", choices=["free", "fee", "unpriced", "license", "closed"]); s.add_argument("--limit", type=int, default=10)
    s = sub.add_parser("poi"); s.add_argument("lat"); s.add_argument("lon"); s.add_argument("category"); s.add_argument("--radius", default="25")
    s = sub.add_parser("things", help="things to do near a point: trails, boat ramps, swimming, fishing, lookouts, cabins"); s.add_argument("lat", type=float); s.add_argument("lon", type=float); s.add_argument("--radius", type=float, default=25); s.add_argument("--limit", type=int, default=10)
    s = sub.add_parser("toilets"); s.add_argument("lat"); s.add_argument("lon"); s.add_argument("--radius", default="25"); s.add_argument("--limit", type=int, default=5)
    s = sub.add_parser("water"); s.add_argument("lat"); s.add_argument("lon"); s.add_argument("--radius", default="10"); s.add_argument("--type", help="spring, hot_spring, waterfall, lake, reservoir, river, creek or fill_point"); s.add_argument("--limit", type=int, default=10)
    s = sub.add_parser("town"); s.add_argument("name"); s.add_argument("--state"); s.add_argument("--radius", default="25"); s.add_argument("--limit", type=int, default=5)
    s = sub.add_parser("forest"); s.add_argument("q")
    s = sub.add_parser("land"); s.add_argument("q")
    s = sub.add_parser("weather"); s.add_argument("lat"); s.add_argument("lon")
    s = sub.add_parser("fire"); s.add_argument("lat"); s.add_argument("lon")
    # Argument names below are the connector's input schema from tools/list on 2026-11-20.
    s = sub.add_parser("trip-check")
    s.add_argument("--start", required=True)
    s.add_argument("--forest"); s.add_argument("--camp"); s.add_argument("--nights", type=int)
    s.add_argument("--rig", choices=["truck", "van", "custom"])
    s.add_argument("--tank-gal", type=float); s.add_argument("--water-gal", type=float)
    s.add_argument("--pump-paved-mi", type=float); s.add_argument("--pump-unpaved-mi", type=float)
    s = sub.add_parser("rig")
    s.add_argument("water_gal", type=float); s.add_argument("gas_gal", type=float); s.add_argument("people", type=int)
    s.add_argument("--nights", type=int); s.add_argument("--mpg", type=float)
    s.add_argument("--water-gal-per-person-per-day", type=float, dest="water_gal_per_person_per_day")
    s = sub.add_parser("orders"); s.add_argument("forest")
    s = sub.add_parser("road"); s.add_argument("camp")
    s.add_argument("rig", help='car, SUV, high-clearance, van, truck, motor home, or what you pull and its length: "24 ft trailer"'); s.add_argument("--date")
    s = sub.add_parser("land-at"); s.add_argument("lat", type=float); s.add_argument("lon", type=float)
    s = sub.add_parser("changes"); s.add_argument("camps", nargs="+"); s.add_argument("--since", required=True)
    s = sub.add_parser("coverage"); s.add_argument("--job")
    s = sub.add_parser("city"); s.add_argument("name", nargs="?", default=""); s.add_argument("--state", default="")
    s = sub.add_parser("routes"); s.add_argument("word", nargs="?", default="")
    s = sub.add_parser("numbers"); s.add_argument("word", nargs="?", default="")
    a = p.parse_args(argv)
    if a.test_run:
        TEST["X-AA-Test"] = "1"

    source = None
    if a.cmd == "root":
        url, data = get("/api/")
    elif a.cmd == "find":
        url, data = get("/api/camps", {"q": a.q, "state": a.state, "cost": a.cost, "water": 1 if a.water else None,
                                       "forest": a.forest, "rules": 1 if a.rules else None, "open": a.open_, "limit": a.limit})
    elif a.cmd == "camp":
        url, data = get("/api/camps/" + urllib.parse.quote(a.slug), {"date": a.date})
    elif a.cmd == "near":
        url, data = get("/api/near", {"lat": a.lat, "lon": a.lon, "radius": a.radius, "limit": 100 if a.cost else a.limit})
        keep_cost(data, a.cost, a.limit)
    elif a.cmd == "poi":
        url, data = get("/api/near", {"lat": a.lat, "lon": a.lon, "radius": a.radius, "type": "poi", "cat": a.category})
    elif a.cmd == "water":        # 11/17: the water records (Montana game forests + every Oregon national forest), nearest first, each with its sources
        url, data = get("/api/water", {"lat": a.lat, "lon": a.lon, "radius": a.radius, "type": a.type, "limit": a.limit})
    elif a.cmd == "toilets":      # 11/17 (Dave: "Does our skill help you with finding a toilet?"): the 20,621 recorded toilets, nearest first
        url, data = get("/api/near", {"lat": a.lat, "lon": a.lon, "radius": a.radius, "type": "toilets", "limit": a.limit})
    elif a.cmd == "town":
        (lat, lon, name, st, *more), also = find_town(a.name, a.state)
        url, data = get("/api/camps", {"q": "%s, %s" % (name, st), "limit": 100}) if float(a.radius) == 25 else (None, {})      # the town's own answer: the same count as its page
        f = data.get("focus") or {}
        if data.get("matched") != "town" or abs((f.get("lat") or 0) - lat) > 0.001 or abs((f.get("lon") or 0) - lon) > 0.001:
            url, data = get("/api/near", {"lat": lat, "lon": lon, "radius": a.radius, "limit": 100})
        keep_cost(data, "free", a.limit, "/api/near" if "/api/near" in url else None)
        data["town"] = {"name": name, "state": st, "lat": lat, "lon": lon, "source": "davelalande.com/towns.json", "also_in_states": also}
        if len(more) > 2:                             # one of our own pages, no town: when the spot closes for a part of the year, `say` has the dates
            data["town"].update({k: v for k, v in more[2].items() if v}, source=more[2]["page"].replace("https://", ""))
    elif a.cmd == "forest":
        if "-" in a.q and re.fullmatch(r"[a-z0-9-]+", a.q):
            url, data = get("/api/forests/" + a.q)
        else:
            url, data = get("/api/forests", {"q": a.q, "limit": 10})
    elif a.cmd == "land":
        url, data = get("/api/lands", {"q": a.q, "limit": 10})
    elif a.cmd == "weather":
        url, data = get("/api/weather", {"lat": a.lat, "lon": a.lon})
        source = "National Weather Service (weather.gov), via davelalande.com/api/weather"
    elif a.cmd == "fire":
        url, data = get("/api/fire", {"lat": a.lat, "lon": a.lon})
        source = "NIFC wildfire incident reports, via davelalande.com/api/fire (reports, not perimeters or restrictions)"
    elif a.cmd == "trip-check":
        url, data = mcp_call("trip_check", present([
            ("forest", a.forest), ("camp", a.camp), ("start", a.start), ("nights", a.nights),
            ("rig", a.rig), ("tank_gal", a.tank_gal), ("water_gal", a.water_gal),
            ("pump_paved_mi", a.pump_paved_mi), ("pump_unpaved_mi", a.pump_unpaved_mi),
        ]))
    elif a.cmd == "rig":
        url, data = mcp_call("rig_math", present([
            ("water_gal", a.water_gal), ("gas_gal", a.gas_gal), ("people", a.people),
            ("nights", a.nights), ("mpg", a.mpg),
            ("water_gal_per_person_per_day", a.water_gal_per_person_per_day),
        ]))
    elif a.cmd == "orders":
        url, data = mcp_call("posted_orders", {"forest": a.forest})
    elif a.cmd == "road":
        url, data = mcp_call("road_to_camp", present([("camp", a.camp), ("rig", a.rig), ("date", a.date)]))
    elif a.cmd == "things":
        url, data = mcp_call("nearby", {"kind": "things_to_do", "lat": a.lat, "lon": a.lon, "radius_miles": a.radius, "limit": a.limit})
        source = data.get("source_credit")
    elif a.cmd == "land-at":
        url, data = mcp_call("land_at", {"lat": a.lat, "lon": a.lon})
    elif a.cmd == "changes":
        if len(a.camps) > 3:
            sys.exit("ERROR: changes takes one to three camps (the connector's own limit).")
        url, data = mcp_call("changes_since", {"camps": a.camps, "since": a.since})
    elif a.cmd == "coverage":
        url, data = mcp_call("what_we_cover", present([("job", a.job)]))
    elif a.cmd == "city":
        url, data = get("/free-camping-near/", parse=city_pages)
        keep_words(data, a.name + " " + a.state, "city")
    elif a.cmd == "routes":
        url, data = get("/daves-routes/", parse=route_pages)
        keep_words(data, a.word, "trip")
        source = "Dave Lalande's camping diary, 2017 to 2020 (davelalande.com/daves-routes/)"
    elif a.cmd == "numbers":
        url, data = get("/free-camping-by-the-numbers/numbers.csv", parse=number_rows)
        keep_words(data, a.word, "key", "what_is_counted")
    else:
        sys.exit("ERROR: unknown command %r. Could not read; that is not the same as none." % a.cmd)
    env = envelope(url, data, source)
    if a.cmd in ("trip-check", "rig", "orders", "road", "land-at", "changes", "coverage"):
        env["request_url"] = tool_record_url(data, url)
        named = tool_source(data)
        if named:
            env["source"] = named
        env["record_date"] = tool_record_date(data)
    print(summarize(env) if a.summary else json.dumps(env, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
