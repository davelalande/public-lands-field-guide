# The order of work

Do the steps in this order. Each step says what to fetch, what to say, and what to hand off. Every claim carries the record's link, source and date (see honesty.md).

Commands below use `scripts/aa.py`. With the MCP connector, the matching tool is named in brackets.

## 1. Land: whose ground is this?

- Start from a camp record: `aa.py find "<place>" --state XX` [`find_camps`], or a town: `aa.py town "<town>" --state XX` [`free_camping_near_town`].
- Read `land_manager` (USFS, BLM, a state or county agency) and `forest` (name and link).
- For a point that is not a camp record, call `land_at`. It answers inside national forests and on BLM land. If it says the point is not on national forest or BLM land, say so, name no manager, and name an office only if a record names it.
- National parks are outside the records by design. State and other named lands are in `aa.py land "<name>"`.

## 2. Rules: lead with them

- Read `rules` on the camp (`aa.py camp SLUG`) [`camp_detail`]. Keys that may appear: `stay_limit_days`, `stay_limit_text`, `stay_limit_status`, `open_season`, `fee_note`, `max_vehicle_length_ft`.
- A closure or season decides whether the trip happens, so say it first. A stay limit is a calm fact: give it when the person asks how long they can stay, or when the camp record itself holds one. Do not volunteer it as a worry.
- No `rules` object means unrecorded. It never means "no limit" and never means "open."
- `stay_limit_status: "None published"` means the source page published no number. Quote that. It is still not permission to stay longer.
- When the person asks how long they can stay and the camp record names no stay limit (or they ask in general), quote the area-wide rule with its source, never a number from memory:
  - Montana national forests: 16 days on one site (Forest Service Northern Region order R1-2025-01, in effect to July 2030), unless posted. Region 1's Idaho forests and the Dakota Prairie Grasslands: 14 days under the same order. Source: https://www.fs.usda.gov/r01/alerts/northern-region-camping-target-restrictions-pallet-prohibition . The connector's `land_at` (or `aa.py land-at LAT LON`) returns the same rule for a point.
  - BLM land: 14 days is the general rule (43 CFR 8365.1-6), unless the office posts otherwise.
  - Other national forests set their own limits by order: say "check the forest's posted orders" and name the office. Do not guess a number.
  - A posted sign or a closer order always wins. A stay limit is never permission to stay where a sign says no.
- Say a camp's `access_note` with its cost: the permit it needs, or the season the public is shut out. A camp without one may still need a permit. Today's fire orders are not in the camp records; `posted_orders` quotes the forest's own alerts page for the forests it reads (see step 7). Name the office.

## 3. Season: spring, summer and fall only

- Dates first: ask for the trip dates, or confirm the ones you assumed (with the year), before any weather or season answer.
- We plan trips for spring, summer and fall. Never plan snow or winter. If the dates fall in winter, say "this guide plans spring, summer and fall trips" and offer a later date. Say it plainly: winter nights are cold, and roads and campgrounds can be closed; nothing in the records says one is open. Dave's rule: when nights drop to about 35 F, he leaves. `plan_route` stops carry `elevation_ft` (USGS 3DEP); on a night from mid-October to mid-May a high camp (over 6,000 ft south of 40 N, over 5,000 ft north) is ranked lower and flagged for cold nights, never excluded.
- `aa.py camp SLUG --date YYYY-MM-DD` returns `season.state` (open, closed, or check) with `why`, for that date. The `check` state means the record does not settle that date: the words are not plain enough to read as one, the season covers only part of the area, the record adds exceptions, or there is an opening date and no closing date and it is October 1 or later. Give the reason in `why`, say "check with the office" and name the office.
- No `season` block means the season is unrecorded. Say so. Do not assume a road or camp is open.
- `aa.py find "" --open YYYY-MM-DD` lists camps whose season window reads open that day. A camp that is not listed is "no record," not "closed."

## 4. Road: the record does not hold it

- Road conditions and passability are not in the records. Do not say a rig "can make it."
- Call `road_to_camp` with the camp and the rig class. It reads Forest Service and BLM road records within a mile of the pin. Quote the road number, the vehicle classes and dates the record lists, and the distance from the road to the pin. It is the record, not today's condition. The record has no SUV, van or truck class: those are shown against both classes. "Unrecorded" means unrecorded: name the office it gives.
- Say what is recorded: `camp_type` (for example drive), whether the land record classes it 4x4 (`aa.py find ... ` with `access` filter on the API), `terrain.slope_pct` (the hillside, not the pad: never call a site level).
- Name the office (the land manager) for current road status. Tell the person to look at signs and gates.

## 5. Water

- `water` on the camp holds the source's own words, or null. Null means "no water recorded here." That is a correct answer.
- `surface_water` names the nearest named stream and its distance. It is a map feature, not a drinking source and not a flow reading.
- Treat all natural water as needing treatment. Say that plainly. Do not rate it safe.
- Stream gauges exist for very few camps. If none is paired, say so.

## 6. Town run

- `services_mi` lists the nearest fuel, groceries, water, dump, propane, pharmacy, hospital and hardware with names and straight-line miles. Null entries are unrecorded.
- The hospital goes on the plan by name, with its phone number: `hospital` on the camp's record. If somebody is hurt: call 911 first, then call the hospital ahead. A nearer `clinic` is named as a clinic, never as the hospital. Never say that an emergency room is open.
- Things to do near the camp: `nearby` with kind `things_to_do`, or `aa.py things LAT LON`. A safety warning on a place is said before anything nice about it.
- `town_name` and `town_mi` give the nearest town. Say straight-line, and that the drive is longer.
- Toilets: `aa.py toilets LAT LON --radius 25` gives the nearest recorded toilets (vault toilets, restrooms; 20,621 on public land), straight-line miles, with the agency. A recorded toilet can be closed for the season: say the record, not that it is open.
- More points: `aa.py poi LAT LON fuel --radius 25`. Categories: potable_water, shower, dump_station, fuel, grocery, laundry, propane, air, mechanic, pharmacy, urgent_care, hospital, hardware, mail, outfitter, coffee (cafes within 25 straight-line miles of a camp record only). Those come from OpenStreetMap: floor, never a survey, and they need the OpenStreetMap credit.

## 7. Fire and weather

- Weather: `aa.py weather LAT LON` [`forest_weather`]. This is the National Weather Service forecast, quoted as written, with its read time. If the forecast shows snow, say "this forecast is outside the seasons we plan for."
- Wildfire reports: `aa.py fire LAT LON`. These are reports of incidents and planned burns within about 100 miles. They are not perimeters, closures or restrictions. A failed read means "could not read," never "none nearby."
- "Can we have a campfire?" We do not know today's yes or no, and say so first. Then name the office: `search_places` with the question, or `posted_orders` with the town or the forest, gives it with its phone or its alerts page.
- For what a national forest has posted about fire, food storage or closures, call `posted_orders` with the forest. Quote its words as written, with the read time. "Nothing posted when we read it" is not "no fire ban"; "Could not read" and "not read" are never none. Never say a thing can be done: the words are the forest's, and signs on the ground and the office win. For anything else, name the forest or field office.

## 8. Rig math

- To answer "where can I camp right now near me," call `camp_now` (one call at a point or town; a headline from each tool, with a `spoken` line). Then call the full tool it names for detail.
- For a trip from one town to another over several nights, call `plan_route` first (straight-line miles; an empty night is a real gap, never filled). For one forest, `plan_four_nights`. Then check each leg with `posted_orders` and `road_to_camp`.
- For a whole trip on given dates, call `trip_check` (the connector, or `aa.py trip-check`): gas and water in the game's rig numbers or your own tank, the forecast inside its window, dated camp fire-rule records and camps near. Give `start` and a `forest` or `camp`; add `pump_paved_mi` and `pump_unpaved_mi` (one way, read off a map) for the gas. A date past the forecast says "no forecast yet". It refuses past dates, and for winter nights it gives a short winter answer (cold, Dave's 35 F rule, warm places to try) instead of the full check. It never says a road or camp can be used.
- Use `rig_math` if the connector is present. Otherwise do the arithmetic yourself and print your assumptions.
- Water: gallons divided by (people times gallons per person per day). State the rate you used. The site's own default is 1 gallon per person per day, an assumption, not a rule.
- Gas: gallons times miles per gallon. State the mpg you used. Count the drive out and back. Straight-line miles understate the road.
- Never claim a fill-up is enough. Say what the arithmetic gives and what it assumed.

## 9. Backup camp

- Every plan has a second camp. `aa.py near LAT LON --cost free --radius 25` gives the nearest camps (the script filters free ones itself).
- Pick one that is small, free and rustic, 5 to 25 straight-line miles away, with its own record link.
- Never use a paid group site as the showcase. If a camp is a paid site, say it is paid.

## 10. Last check

Before you finish:

1. Does every camp have its link, source and record date?
2. Is every unrecorded thing named as unrecorded?
3. Is each distance labeled straight-line?
4. Did you avoid "open," "legal," "passable" and "safe"?
5. Did you name the office to confirm with (the camp's land manager)?
6. Did you add the credit line?
7. On the morning of the trip, run `changes_since` for the camps (MCP) to see what is new since the plan, then tell the person to re-check the forecast and call the office. "Nothing new in what we watch" is not the same as nothing changed. `changes_since` does not read fire orders or closure orders: re-run `posted_orders` for the forest to see what it has posted now.
8. Is the plan saved? Then `trip_plan` with action `check` and its id does item 7 for every night in one call: weather alerts, seasons, camp records and the orders posted by the forests we read. Pass on what it could not read, then the office.
