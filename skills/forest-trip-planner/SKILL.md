---
name: forest-trip-planner
description: Plans a multi-night camping trip in US national forests the way people use a forest, and hands the person a link that opens the same plan in the American Adventurer trip planner on their phone. Each night is an area (one possible camp plus up to three backups within 3 miles), each day is a real move of about 10 to 45 miles to a new area, a short trip is a loop, a long trip stays a few nights in each area, and a move may cross into the next forest. Use when someone asks for a plan of several nights in a national forest, possible free camps with backups, a road-trip camping plan, where to head tomorrow, or what the Forest Service road record says for each camp in a plan. Each camp comes with its record, its road sentence and a straight-line distance. It never says a place is open, legal, passable or safe.
license: MIT-0. Credit is welcome, never required.
compatibility: Needs internet access to https://davelalande.com. scripts are not needed: plain web fetches of the public forest files are enough. Works with the davelalande.com MCP connector when present (https://davelalande.com/mcp, no sign-in).
metadata:
  author: Dave Lalande (American Adventurer)
  version: "1.1.11"
  home: https://tinycorp.ai/install
---

# Forest trip planner (American Adventurer)

The planner is a page at https://davelalande.com/planner/. A person picks a national forest and taps possible camps into nights. Each night is an area: one possible camp plus up to three backup camps within 3 miles (straight line). Each day is a move to a new area. The person picks a vehicle and a start date, and gets a packing list and a link. The plan lives on their phone and works with no signal once saved.

You can make the same plan for a person and hand them the link.

## How people use a forest (the rule, in four lines)

- **A night is an area.** One possible camp and up to three backups within 3 miles (straight line). If the camp is taken, roll to the next backup: minutes, not an hour. A camp with no backup says so: "No other free drive-up camp within 3 miles (straight line)."
- **A day is a move.** About 10 to 45 miles (straight line) to a new area, aiming for 25. The drive is longer. Every night is at least 10 miles from every other night, not only the one before. Never chain nearest camps: that gives nights a mile apart, which is one night in one place.
- **A short trip is a loop.** 1 to 5 nights: a new area every night, and the last one within a day's move (45 miles or less) of night 1. A long trip (6 to 14 nights) stays about 3 nights in each area, never more than 5 in one, then moves. A one-way trip starts at one end of the forest's free camps and heads toward the other end; do not promise it finishes there.
- **Home forest first.** Use a neighboring forest only when the named forest runs out of areas a day's move apart, or when the person asks. When a move crosses into the next forest, say so, and say to look at the drive.

## Travel style: ask how much time off they have

When the person has not said, ask once: "How much time off do you have: a few days, a week or two, or out for the season?" Pass the answer as `style` (connector) or follow the same row by hand. Leave `style` out for a plain 1 to 5 night trip or when they do not say.

| | `hop`: a few days | `hop_stay`: a week or two | `season`: out for the season |
|---|---|---|---|
| Nights in one area | 1 | about 3 (2 to 4), never more than 5 | about 4 (2 to 7), never more than 7 |
| The move | small, 10 to 45 mi (straight line) | a big hop, 45 to 150 mi (straight line), aiming for 100, into the next forest between stays | small or big, picked on the day |
| Forests | the named forest; a neighbor only when it runs out of areas | starts in the named forest and moves on, up to 5 forests | starts in the named forest and moves on, up to 5 forests |
| Route | loop (default) or one-way | one-way (default); a loop only when the last stay ends within 45 mi (straight line) of the first | one-way only |
| Plans | 1 to 14 nights | 4 to 14 nights (under 4 is one stay) | the next 14 nights, then plan again |

- A big hop never crosses a pair of forests the records list as split by a mountain range or water (`no_hop` in areas.json). A pair the road data could not reach is not on that list. If no other forest in range has a free area, the move stays in the forest and says so.
- If a loop does not come back (the last stay is over 45 mi from the first), the plan is one-way and the answer says "You asked for a loop, but this trip does not come back around." A season plan is always one-way and says so. `hop` with `shape: stay` is a new area every night, and says the stay shape was not used.
- A season plan is a sketch. Only the first stay is firm. Every later stop says "Possible next area. Check the National Weather Service forecast and the smoke map the morning you move." (the answer carries the forecast and smoke links; by hand, see Tomorrow's target below).
- At 5 nights (7 in a season) say: "5 nights is the most this planner puts in one area. Many national forests limit a stay in one spot to 14 days, and some allow fewer. Check this forest's own rule." Name a forest's real limit only when you hold and link its posted rule.
- Say once: "Every distance is a straight line; the drive is longer." Never give a drive time or a drive distance for a hop.

### How far apart: `hop_mi`

Moving to a spot nearby will not get you around weather. A storm or smoke plume often covers a whole forest, so for a person who wants to leave the weather, use `hop_mi` to make the nights farther apart, in another forest. Pass it with a `style`:

| `hop_mi` | Aims for | Accepts (straight line) | Where |
|---|---|---|---|
| `nearby` | 25 mi | 10 to 45 mi | the same forest first |
| `next_forest` | 100 mi | 45 to 150 mi | another forest |
| `far` | 200 mi | 150 to 250 mi | another forest |
| a number, 10 to 250 | that many mi | half of it to 1.5 times it, kept inside 10 to 250 | another forest from 45 up |

- Left out: `hop` uses `nearby`; `hop_stay` and `season` use `next_forest`. A number outside 10 to 250 is an error. With a `hop_mi` and no `style`, the tool picks one (hop for 5 nights or fewer, else hop_stay) and says so.
- If no forest on our records has a free area at that distance, the answer says so with both distances ("No forest on our records has a free area 150 to 250 mi (straight line) from here. The nearest that works is 118 mi: Rio Grande National Forest. Planned at 118.") and plans at the nearest distance that works. Never swap it silently.
- Past 150 mi the road evidence is thinner: our road data reaches only some pairs of forests that far apart, and a pair it cannot reach is unknown, never banned. Four pairs are banned only past 150 mi (`no_hop_far` in areas.json); five are banned at any distance (`no_hop`).

### A big hop into another forest

It comes with a `leap`. Say the new area and its backups first. Then the miles and the way ("104 mi southeast (straight line). The drive is longer."), and give the directions link. Never give a drive time. Say what is not checked: seasonal road closures, snow and today's roads. "Arrive before dark" is part of the plan.

## When to use it

- "Plan 3 nights of camping in the San Juan."
- "Give me possible free camps, with backups, in the Custer Gallatin for a high-clearance truck."
- "Where should I head tomorrow?" (see Tomorrow's target).
- "Check this planner link" (a link that starts with `https://davelalande.com/planner/?forest=`).
- The person has one forest in mind. For a route from one town to another, use the connector's `plan_route`. For a trip with gas and water arithmetic and the forecast, use `trip_check`.

## Tools, in this order

1. **`plan_forest_trip`** (connector, only if your connector lists it). Needs one of: `forest` (a name, spelled loosely), or where they start: `town` ("Bozeman, MT") or `lat` and `lon`. Send both when you know both: night 1 is then close to the town, and `start_from` says how far. A town alone uses the closest national forest. Optional: `nights` (1 to 14, default 3), `start_date` (YYYY-MM-DD), `vehicle` (`car`, `awd`, `hc`, `4x4`), `free_only`, `style` (`hop`, `hop_stay` or `season`; see Travel style), `hop_mi` (how far apart the stops are; see How far apart), `shape` (`loop`, `oneway` or `stay`; a loop is the default when there is no `style`), `other_forests` (leave it out: the plan stays in the named forest and goes into a neighboring one only when the named forest cannot give every night an area; true if the person asked to go into the next forest; false keeps every night in the named forest). Each stop returns the camp, its page, the road sentence, the nearest mapped waterfall, spring, lake or creek, the move from the stop before ("Move: 25 mi northeast (straight line)."), up to three backups in the same area (a stop with none says so and may name the nearest camp as a far backup), and a Google Maps directions link. The answer ends with how the trip was shaped, the line back to night 1 for a loop, and `planner_link`. Give the person that link. A camp can carry an `access_note` (a permit it needs, or a time when it is closed): say it right after the camp's name. With a `start_date` it also has one `birds` line for the month of night 1: birds people report in that forest, not a promise. Pass it on with its credit.
   If `plan_forest_trip` is not in your connector's tool list, use "By hand" below. The result is the same kind of link.
2. **`road_to_camp`** (connector). One camp's road record, in full. Use it when the person asks about one camp in a plan.
3. **`camp_now`** (connector). On the day, at a lat/lon or a town: whose land, nearest free camp, nearest water, toilet, fuel, grocery, the forecast. Use it when the person is already there.
4. **`search_places`** (connector, if your tool list has it). Use it when the person gives a place name and you do not know which forest it is in: it returns the page on davelalande.com and the kind of place. Then plan with the forest it names.
5. **`nearby`** (connector), when somebody wants to look for rocks or pan for gold on the trip: kind `rockhounding` or `gold panning`, near the area you have in mind. By hand: https://davelalande.com/rocks-and-gold/places.json . 16 places in Arizona, California, Nevada, Oregon, Utah and Washington, read December 28, 2026. Say "BLM says" (or the refuge), the warning first, then the limit, then the office phone. Never say that a place is open, that there is gold, or that a person may collect at a camp. If none is near, say that our list is short.

Without the connector: https://davelalande.com/api/ describes the keyless API (no sign-in). Camp pages are at `https://davelalande.com/camps/found/<camp-slug>.html`.

## Two public data files

Both are plain JSON, free, no sign-in, and each carries its own credit line.

- https://davelalande.com/trip-plans/plans.json: one ready-made free trip for each of 75 national forests, with the road sentence for each camp and a planner link. Start here when the person names a forest and wants an example fast. Possible camps, not reservations. Built from records, not driven.
- https://davelalande.com/spring-2027/roads.json: the dates the Forest Service lists for the forest roads that reach our camps, 65 forests (credit "Road dates: American Adventurer (davelalande.com)"). Use it when the person asks when a forest's roads are listed for vehicles. A listed date is the earliest the Forest Service plans to allow motor vehicles; snow and mud decide the real day, so say "listed" and send the person to the ranger district. If the date you are asked about is November to April, say: plan now, go in spring.

## The link

```
https://davelalande.com/planner/?forest=<forest-slug>&n=<camp>~<backup>~<backup>~<backup>,<camp>~<backup>&x=3.2.2&s=s&d=20270514&v=hc
```

- `forest`: the forest slug, for example `san-juan-national-forest`.
- `n`: one stop (one area) per comma, in order. Each stop is the camp first, then up to three backups, joined by `~`. Camp slugs exactly as the pack writes them.
- `x`: optional. Nights at each stop, in trip order, dots between: `x=3.2.2` is 3 + 2 + 2 nights. Left out, every stop is 1 night. Each number is 1 to 5 (1 to 7 with `y=se`).
- `s`: optional. The shape: `l` loop, `o` one-way, `s` stay. Left out, it is a loop.
- `f2` and `n2`: optional. Stops in a second forest, written like `n` (a third forest is `f3` and `n3`). `n` holds only camps of `forest`. `o` says which forest each stop comes from, in trip order (1 is `forest`, 2 is `f2`, 3 is `f3`); it is needed only with `f2`.
- `y`: optional. The travel style: `h` hop, `hs` hop and stay, `se` season. With a style a plan may use up to 5 forests (`f4`, `n4`, `f5`, `n5`, written like `f2` and `n2`).
- `h`: optional. How far apart the stops are (`hop_mi`): `n` nearby, `x` next forest, `f` far, or a number of miles from 10 to 250.
- `fish` and `fishmi`: optional, for forests in Montana, California, Washington, Wyoming, Oregon and Utah. The planner then shows only the camps near a water with that fish on record: `fish` is `trout`, `cutthroat`, `any` or one fish, such as `brook-trout`, `golden-trout` or `kokanee`; `fishmi` is `1` or `5` (straight-line miles). Say "on record", with the years (Oregon's map gives none: say so): it is a record, not a promise of fish. Protected fish are not in it, and neither is any cutthroat in Wyoming, Oregon or Utah. A fish the forest has no record of is ignored.
- `d`: optional start date, `YYYYMMDD`. `v`: optional vehicle, one of `car`, `awd`, `hc`, `4x4`.
- Vehicle words for the person: `car` Ordinary car; `awd` SUV or crossover with all-wheel drive; `hc` High-clearance truck or SUV; `4x4` 4x4 with low range.
- Keep the whole link under 1,900 characters. If it runs over, drop third backups first, then second backups, then first backups, and say so. Never drop a night's camp.
- A slug the planner does not hold is dropped, and the planner says so in one line. Never make up a slug.
- Links made before this change (no `x`, `s`, `f2` or `o`; 2 backups a night at most) still open exactly as they did.
- The link holds no name, no place and nothing about the person.

Three real examples (Coconino and Inyo, vehicle `hc`):

```
A 3-night loop, a new area each night:
https://davelalande.com/planner/?forest=coconino-national-forest&n=angel-valley-dispersed-camping-area-az-34805n111881w~javalina-dispersed-camping-area-az-34812n111894w~surprise-dispersed-camping-area-az-34823n111906w,long-lake-dispersed-camping-az-34780n111205w~soldier-long-lakes-az-34788n111217w,usfs-dispersed-camp-az-2-az-34759n111654w&v=hc

A 7-night stay (3 + 2 + 2 nights, `x` and `s=s`):
https://davelalande.com/planner/?forest=coconino-national-forest&n=angel-valley-dispersed-camping-area-az-34805n111881w~javalina-dispersed-camping-area-az-34812n111894w~surprise-dispersed-camping-area-az-34823n111906w,long-lake-dispersed-camping-az-34780n111205w~soldier-long-lakes-az-34788n111217w,usfs-dispersed-camp-az-2-az-34759n111654w&x=3.2.2&s=s&d=20270610&v=hc

Two forests (Inyo, then Sierra, then Inyo again; `f2`, `n2`, `o=121`):
https://davelalande.com/planner/?forest=inyo-national-forest&n=glass-creek-cg-ca-37752n118990w~big-springs-cg-ca-37749n118940w~hartley-springs-cg-ca-37772n119037w,casa-diablo-ca-37598n118595w&f2=sierra-national-forest&n2=d-spur-ca-37504n119453w~grizzly-creek-ca-37526n119465w~quartz-mountain-ca-37532n119449w~grizzly-pass-ca-37505n119493w&o=121&d=20270610&v=hc
```

## The other link: the trip on one page

```
https://davelalande.com/trip/?camps=<slug>,<slug>&start=YYYY-MM-DD
```

The planner link holds one forest at a time with backups for each night. This one holds just the camps the person settled on, from any forest or BLM land, and it prints. Hand it over at the end, when they want the trip on a phone or on paper.

- Up to 12 camp slugs, in the order of the nights, one night each. `start` is the first night. `&end=` is optional: leave it out. More than 12: the page shows the first 12 and a link that opens the rest, starting on the next date.
- It opens on the trip: each night with its date, a small map, cost and season.
- Each night shows the camp's permit or closure for its date: "Closed", "Listed as closed", "Road closed", "No camping", "Check first", "Check before you go", or what the camp needs ("Permit needed, not free" or "Pass needed, not free"). The printed page and the GPX file say it too.
- **Still read each `access_note` yourself and say it.** Never put in a camp whose note says closed on that night: the page shows it as closed, but the person needs another camp.
- Backups do not go in. Name them in your answer.

A real example, two camps in the Lolo:

```
https://davelalande.com/trip/?camps=lakeside-campground-mt-47306n113576w,richmond-ridge-09-mt-47288n113537w&start=2027-06-10
```

## By hand (no connector)

1. Fetch https://davelalande.com/planner/f/index.json. `forests` is a list of `[name, camps, slug, states, kind, bytes]`. Find the forest. If two match, ask the person which.
2. Fetch https://davelalande.com/planner/f/<slug>.json. The pack holds `forest` (name, states, `road_data`) and `camps`. Each camp has `s` (slug), `n` (name), `la`, `lo`, `cost` (`free`, `fee`, `unpriced`, `license`), `ct` (`drive`, `walk`, `boat` and others), `el` (feet or null), `road` (or null), `water` (or null), and sometimes `w`: words from the camp page's own label, such as "permit needed" or "pass required". Say them right after the cost: "Free, permit needed".
3. Build the pool: camps where `cost` is `free` and `ct` is `drive`. Walk-in, hike-in and boat-in camps are never a drive-up night. Skip camps whose `mgr` or name says national park or NPS. If the person asks for fee camps too, add `cost` `fee` and label each "Fee". Never call a camp free unless `cost` is `free`. **Then check permits and closures:** the pack does not hold them all (a closed camp has `cost` `unpriced` there). For each camp and backup you are about to name, read `https://davelalande.com/api/camps/<slug>?date=YYYY-MM-DD` with that night's date. If it has an `access_note` (a permit it needs, or a season when the public is shut out), say it right after the name. If its `cost` there reads `license`, it needs a license, a permit or a pass on that date (say which one, from its note or `cost_evidence`): it is not a free night, so take the next camp in the area. If its `cost` there reads `closed`, or the note says closed, listed as closed, road closed, no camping, check first or check before you go, or that the public is shut out on that date or can be, take the next camp too.
4. Make areas: take the pool camp with the most other unplaced pool camps within 3 miles (straight line; ties to the smaller slug). It is an area's camp; its backups are the up to 3 nearest of those camps. Mark them all placed and repeat. A camp alone is an area of one. Backups come only from the area, never from farther away; if there are none, say "No other free drive-up camp within 3 miles (straight line)." and you may name the nearest pool camp out to 15 miles as a far backup the person can add.
5. Night 1: the area with the most backups. Each next night is a move to a new area 10 to 45 miles away (straight line), aiming for 25 (when two fit, take the one nearer 25, then the one with more backups), that is at least 10 miles from every night already chosen, and does not turn back toward the one before. For a loop, the last area is within 45 miles of night 1. For a one-way trip, each move gains ground toward the other end of the forest's free camps. If no area is 10 to 45 miles away, look 5 to 60 and say "Short move" or "Long move". Never pick the nearest camp.
6. Count nights: 1 to 5 nights, one per area. 6 to 14 nights, stay about 3 per area (7 nights is 3 + 2 + 2), never more than 5 in one; if nights are left over, say "We plan no more than 5 nights in one area, so 2 nights are left out." and call a good area "a good area to stay up to 5 nights". If the forest has fewer areas a day's move apart than the trip needs, give the areas it has and say so: "Our records hold 2 free drive-up areas within a day's move here, so this plan has 2." Never pad, never repeat a camp. In a thin forest a national forest fee campground may stand in for a night, labeled "fee campground (not free)"; never as a backup.
7. A neighboring forest: only when the named forest runs out of areas, or the person asks. Fetch https://davelalande.com/planner/f/areas.json: `forests` maps each slug to rows `[la, lo, camps]`, one per area. A forest is a neighbor when one of its areas is within 45 miles of one of yours. Fetch that forest's pack, build its areas the same way, and say "This move crosses into <Forest name>. Look at the drive before you count on it." At most 3 forests in one plan.
8. Say each move: "Move: 25 mi northeast (straight line)." (compass: eight 45-degree sectors, north, northeast, east and so on; "Short move" only under 10 miles, "Long move" only over 45) and after a loop "Back to night 1's area: 12 mi (straight line)." Build the link as above and give each night its camp page link. Read the road for each camp with the table below.

If you can run code, this does steps 3 and 4 and lists the moves (a few seconds on the biggest forest). Then you choose the nights:

```python
import json, math, re, urllib.request
slug = "san-juan-national-forest"          # the forest's slug from index.json
pack = json.load(urllib.request.urlopen("https://davelalande.com/planner/f/%s.json" % slug))
def mi(a, b):                               # straight-line miles
    p = math.pi / 180
    h = math.sin((b["la"] - a["la"]) * p / 2) ** 2 + math.cos(a["la"] * p) * math.cos(b["la"] * p) * math.sin((b["lo"] - a["lo"]) * p / 2) ** 2
    return 7917.6 * math.asin(math.sqrt(h))
pool = [c for c in pack["camps"] if c["cost"] == "free" and c["ct"] == "drive" and c.get("la") and c.get("lo")
        and not re.search(r"national park|\bNPS\b", (c.get("mgr") or "") + " " + c["n"], re.I)]
by = {c["s"]: c for c in pool}
near = {c["s"]: sorted((mi(c, d), d["s"]) for d in pool if d is not c and abs(d["la"] - c["la"]) < 0.045 and mi(c, d) <= 3) for c in pool}
left, areas = set(by), []
while left:                                 # the camp with the most unplaced camps within 3 mi starts the next area
    s = min(left, key=lambda s: (-sum(t in left for _, t in near[s]), s))
    grp = [t for _, t in near[s] if t in left]
    areas.append((s, grp))                  # (the night's camp, every camp within 3 mi, nearest first); backups = grp[:3]
    left -= {s, *grp}
def moves(i):                               # the other areas 10 to 45 mi from area i, as (miles, area number)
    return sorted((round(mi(by[areas[i][0]], by[a[0]])), j) for j, a in enumerate(areas) if j != i and 10 <= mi(by[areas[i][0]], by[a[0]]) <= 45)
```

Without code, 3 miles is about 0.043 degrees of latitude and about 0.043 divided by the cosine of the latitude in longitude; group camps whose `la` and `lo` sit that close, then check the distance of any doubtful pair.

## Tomorrow's target

When a person asks "where should I head tomorrow?", they want to move to the area with the better forecast. Do it by hand:

1. Take tonight's area and up to 6 other areas 10 to 50 miles away (straight line), in this forest or a neighbor. In each of the 8 compass directions keep the one with the most backups.
2. For each, read `https://davelalande.com/api/forecast3?lat=<la>&lon=<lo>`. The next full day is `days[1]` (`day`, `high`, `low`, `short`, `pop` for the chance of rain or snow, in percent). `smoke` holds `alerts` (a list), `forecast_words` (the forecast's own words about smoke or haze, or null) and `hms` (`none`, `light`, `medium` or `heavy`, the satellite smoke map for the day `hms_day` names, which is a day of smoke already seen, not tomorrow's).
3. Compare the facts: smoke alerts or smoke words first, then a Red Flag Warning, snow, rain chance (70% or more is a lot), thunder in `short`, and an overnight low of 35 F or colder. Name the area with the fewest of those, with its distance and compass direction (straight line), and say what the forecast says in its own words. If the best area is no better than tonight's, say moving does not change tomorrow's weather much.
4. Say where it came from: "Forecast: National Weather Service, read <time>. Smoke: NOAA satellite smoke map for <day>; it shows that day's smoke, not tomorrow's. A forecast is not a condition report." If `smoke` could not be read, say the smoke map was not read; never say "no smoke" from silence.

Never promise weather. These are forecasts, not conditions, and they change.

## Road sentences (use these words)

Surface words: `native material` = dirt; `improved native material` = improved dirt; crushed aggregate or gravel = gravel; asphalt, paved, bituminous = paved. Unknown surface: leave the surface sentence out. Give distances from each camp's own pin.

| The pack says | Say |
|---|---|
| `road` has `maint` 3, 4 or 5 | "Road kept for cars." "Forest Road 616A, 0.02 mi from the pin (straight line). The Forest Service keeps it for passenger cars (maintenance level 3)." |
| `maint` 2 | "High-clearance road." "Forest Road 568, 0.1 mi from the pin (straight line). The Forest Service keeps it for high-clearance vehicles, not ordinary cars (maintenance level 2)." |
| `road` present, `maint` null | "Road level not given." "The record does not give its maintenance level." |
| `road` null, `road_data` is 1 | "No road mapped within 1 mi (straight line)." "No Forest Service road is mapped within 1 mile (straight line) of the pin. The way in may be a county road, or it may not be mapped." |
| `road_data` is 0 | "No road data for this forest." "The Forest Service road map holds no data for this forest, so we cannot say what the road is like." |

If the road is more than 0.25 mi from the pin, add: "That road is 0.4 mi from the pin (straight line), so it may not be this camp's road." A silent record is not "easy" and not "rough". It is silence; say so.

## What you must say to the person

Say each of these, near the link:

- These are possible camps, not reservations. Some will be taken, and you will find others.
- Every distance is a straight line, not the road. The drive is longer.
- The nearest mapped road is not always the way in. This is the record, not today's condition. Check with the ranger district.
- Credit: "Camp records: American Adventurer (davelalande.com)". In an answer to a person we ask for it and never require it. If you publish the records (a page, an app, a data file), credit is required, with "© OpenStreetMap contributors": https://davelalande.com/terms/ .

## If somebody is hurt

Say "call 911 first". Then the nearest hospital from the camp's record, with its phone, and tell them to call ahead. The record is `hospital` in `https://davelalande.com/api/camps/<slug>`, or `if_someone_is_hurt` in `camp_detail`.

Put one line for each area on the trip sheet, or in your answer when there is no sheet. The planner page and the trip page do not print it:

```
If somebody is hurt: call 911 first. Nearest hospital: <name, town>, <miles> mi (straight line), <phone>. Call ahead.
```

- A clinic is never called the hospital. When the record names a nearer `clinic`, say "clinic" and "check its days and hours first", and still give the hospital.
- The drive is longer than the straight line. No phone on the record: say so. No hospital on the record: say "call 911" and stop there. Never say that an emergency room is open.

## Food and bears

Many national forests have an order on how to store food, and it can decide what a person packs: a bear canister, a locked box, or a closed hard-sided vehicle. Each camp's record has it as `food_storage` (`camp_detail`, or `https://davelalande.com/api/camps/<slug>`). Put one line for each area on the trip sheet, in the words of its `text`, with the link to the order. Where the order does not list a car, never say that the car will do. "We found no order" is not an all-clear: lock up food, trash and anything with a smell, and ask the ranger office. All 48 orders: https://davelalande.com/bear-food-rules/

## Water near old mines

When a camp's note or a water's `advisories` says "Bring your own water" or "Do not drink", put it on the trip sheet for that night and count that night's water as carried. Never write "filter or boil" for it: that does not take arsenic or lead out.

## A night for stars

When the dates are open, https://davelalande.com/night-sky/index.md has the 2027 meteor showers with their Moon and best hours, and free camps with few lights around them. Never promise a clear sky.

## Never say

"Passable", "legal", "safe", "easy", "can make it", "you may camp here", or that a camp or a road is open. Do not call a camp free unless its record says free, and never leave out a permit its `access_note` names. Do not rate road difficulty. About weather: never "clear skies ahead", "best weather", "smoke-free", "clean air", "good to go" or "worth the drive", and never a health word for smoke. About campfires: never that one is allowed. We do not know today's yes or no; the ranger district does.

## Three worked examples

### 1. "Plan 3 nights in the San Juan for a high-clearance truck." (if your connector lists `plan_forest_trip`)

Call: `plan_forest_trip(forest="San Juan", nights=3, vehicle="hc")`. Answer, abridged (San Juan holds only 7 free drive-up camps, in 5 areas, so two nights have no backup and the answer says so):

```
A possible 3-night trip in San Juan National Forest (night 1 Dispersed camp near Treasure, night 2 Buckles Dispersed Campground, night 3 Dispersed campsite). A 3-night loop: a new area each night, ending 20 mi (straight line) from night 1.
Night 1: Dispersed camp near Treasure, Colorado (Free). Elevation: 7,971 ft
  3 free drive-up camps within 3 miles (straight line). Backup 1: 0.2 mi from night 1's camp (straight line). Backup 2: 0.8 mi.
  Road: No Forest Service road is mapped within 1 mile (straight line) of the pin. The way in may be a county road, or it may not be mapped.
Night 2: Buckles Dispersed Campground (Free). Move: 21 mi south (straight line).
  No other free drive-up camp within 3 miles (straight line).
Night 3: Dispersed campsite (Free). Move: 23 mi northwest (straight line).
  No other free drive-up camp within 3 miles (straight line). The nearest is Jackson Dispersed Campground, 13.4 mi away (straight line).
Back to night 1's area: 20 mi (straight line).
Vehicle: For all 3 camps no Forest Service road is mapped within 1 mile, so we cannot say.
Link: https://davelalande.com/planner/?forest=san-juan-national-forest&n=dispersed-camping-co-37390n106843w~dispersed-camping-co-37391n106840w~dispersed-camping-co-37397n106832w,buckles-dispersed-campground-co-37087n106838w,dispersed-campsite-co-37283n107172w&v=hc
```

You tell the person: three possible nights a day's move apart, the link, that two nights have no backup within 3 miles, and that the record cannot say what the roads are like. Then the three standing lines and the credit. Do not add backups from farther away to fill the gap.

### 2. "Three nights in the Coconino in an ordinary car." (by hand)

Pack `coconino-national-forest.json`: 19 free drive-up camps, in 11 areas (December 25, 2026). Night 1 is the area near Angel Valley (3 camps, backups at 0.8 and 1.9 mi). Move 38 mi east to night 2, Long Lake (a camp alone in an ordinary car: Soldier / Long Lakes, 0.9 mi away, is by a road kept for high clearance). Move 26 mi west to night 3 (a camp alone: "No other free drive-up camp within 3 miles (straight line)."). Back to night 1's area: 13 mi (straight line). Some camp records are named for the forest itself, so two camps in one area can share a name; give each its camp page link.

```
Link: https://davelalande.com/planner/?forest=coconino-national-forest&n=angel-valley-dispersed-camping-area-az-34805n111881w~javalina-dispersed-camping-area-az-34812n111894w~surprise-dispersed-camping-area-az-34823n111906w,long-lake-dispersed-camping-az-34780n111205w,usfs-dispersed-camp-az-2-az-34759n111654w&v=car
```

The nearest-camp rule would have put all three nights within 1.0 and 0.6 mi of each other. That is not a trip.

### 3. A forest with no road data (Malheur, 3 nights, if your connector lists `plan_forest_trip`)

`plan_forest_trip(forest="Malheur", nights=3)` answers each stop with: "The Forest Service road map holds no data for this forest, so we cannot say what the road is like." and the vehicle line: "For all 3 camps we hold no road record, so we cannot say." Each of Malheur's areas is a single camp, so each stop says "No other free drive-up camp within 3 miles (straight line)." The link opens the plan as normal:
`https://davelalande.com/planner/?forest=malheur-national-forest&n=slide-creek-or-44342n118657w,head-o-boulder-forest-camp-or-44755n118692w,elk-creek-or-44246n118398w`
Pass that on: the plan is possible camps with no road record behind them, and the ranger district is the next call.

## Check a link a person gives you

Split `n` on commas (stops), then on `~` (camp, then backups). If there is an `n2`, split it the same way, and read `o` to see which forest each stop belongs to. Look each slug up in the forest's pack. Say what the pack holds for each: cost chip, road sentence, nearest waterfall, spring, lake or creek. With `x`, say how many nights each stop gets. Say which slugs the pack does not hold, and do not guess about them. Old links (2 backups a night at most, no `x`) are fine: read them the same way.

## Credit

When an answer uses a record from the American Adventurer camp records, please end it with: **Camp records: American Adventurer (davelalande.com)** and the record link. Where the record's source names OpenStreetMap, add: © OpenStreetMap contributors. Arithmetic and checklists are not records and need no credit line.
