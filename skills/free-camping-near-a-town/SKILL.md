---
name: free-camping-near-a-town
description: Free camping near a town, boondocking near a town, dispersed camping near a town, free campsites near a city, and where can I sleep in my truck near a town. Answers that one question in one short answer. Use when someone names a US town and wants camps they can stay at for free. Lists the free camps on record within 25 miles, nearest first, each with its record link, source and record date, says when a camp needs a permit, gives a big city's 100-mile page when there is one, and says "unrecorded" for anything the record does not hold. For a whole trip plan, use the Public Lands Field Guide.
license: MIT-0. Credit is welcome, never required.
compatibility: Needs internet access to https://davelalande.com. scripts/near_town.py needs Python 3.8 or newer and nothing else. Works with the davelalande.com MCP connector when present.
metadata:
  author: Dave Lalande (American Adventurer)
  version: "1.1.11"
  home: https://tinycorp.ai/install
---

# Free Camping Near a Town

One job: a person names a town, and you answer with the free camps on record nearby. Short, linked, dated. Good news first, because free camping is everywhere.

## Pick your tool, in this order

1. **The davelalande.com connector**, if it is in your tool list: `free_camping_near_town` with the town, the state and limit 5. It also returns the town's page link and, for 170 cities and hub towns, `city_page`: the page of free camps within 100 miles.
2. **`scripts/near_town.py`**, if you can run Python: `python scripts/near_town.py "Sisters" --state OR` (add `--json` for the full envelope). Standard library only, read-only.
3. **A plain fetch** of `https://davelalande.com/api/` (its `how_to_use` text names the routes).

## The answer, in this shape

```
11 free camps are on record within 25 miles of Sisters, OR. The five nearest:
1. Sisters Cow Camp, 3.3 mi, Forest Service. Vault toilet at the camp. <record link>
...
Each is free on its record's evidence. Miles are straight-line, not drive miles.
The Sisters page: <town page link, only if the tool returned one>
Want water nearby, the forecast, or a four-night plan?
Camp records: American Adventurer (davelalande.com)
```

Lead with the count. Then up to five camps, nearest first, each with its record link. Fixed wordings and the two special cases are in [references/answer-shape.md](references/answer-shape.md).

## Rules

- List only records whose cost is free. A fee or unpriced record never appears in the free list.
- **Closed camps.** A closed camp has `cost` `closed`, so it is in no free list or count. When one is near, name it in one line, with its note: "Closed by the record, so not counted above." "Listed as closed" means the Forest Service's record says closed. The script does this.
- **"Check first" or "Check before you go".** If a note starts that way, the record says closed with no reason, two sources disagree, fires closed camps in that area and we found no word on this one, or BLM's page does not plainly say you may camp there. The camp counts as free on record, and you do not offer it: name it in one line and say to call the ranger station. The script does this too.
- **How you get there.** The tool and the script split the count in three: drive-up on the record, walk or boat, and no way in on the record. Pass that line on in those words. Never say "you can drive to all of them": it is the record, not today's road. On December 24, 2026 none of the 10 free camps near Pasadena, California was drive-up on the record.
- **A trailer, a motor home, a length.** Send `rig` ("24 ft trailer") to `free_camping_near_town`, `camps_near` or `find_camps`. Pass on what the road record and the site record say, and "not recorded" where nothing is. Never say that it fits, and never read "not recorded" as yes or as no.
- **Hookups, reservations, open tonight.** We hold none of the three: say so first. If the record has `recreation_gov` (fee campgrounds only), give that link for the price, the open dates and the reservation. Otherwise name the office.
- When a note says "Bring your own water" or "Do not drink", say it, and never tell the person to filter or boil that water: a filter does not take arsenic or lead out.
- `fee` null means the price is not known. Never say free.
- If a camp has an `access_note` (a permit it needs, or a season when the public is shut out), say it right after the name. A free permit is "free, with a permit," never only "free." A camp whose `cost` reads `license` is not free: it needs a license, a permit or a pass. Say which one.
- **A city.** 170 cities and hub towns have a page of the free camps within 100 straight-line miles that are drive-up on the record, with which way to drive and the lowest camps for the cold months. Give it when the person starts from a city, or when nothing is on record within 25 miles. The script prints it. Without the script, take the link from the list at https://davelalande.com/free-camping-near/ .
- **The town's page.** 2,654 towns in 44 states have one: it counts the free camps within 25 straight-line miles and lists the closest, up to 50, with the recorded road to each drive-up one ("Forest Service road: high clearance, dirt"). That is the record, not today's condition. Show the link when the tool returned it (`town_page`), or take it from the list at https://davelalande.com/near/ . Never build a URL by hand.
- **No signal, Montana only.** https://davelalande.com/offline/ is a free copy of 4,639 Montana camps on public land, 4,389 of them free, to keep on a phone (PDF, GPX, KML or one zip; no account; records of December 26, 2026). Each camp has the nearest hospital, fuel and stores on record, in a straight line. On an iPhone, take the PDF. A saved copy cannot know today's closures or fire bans. Montana only: no other state has one yet. 22 state wildlife area and boat camps are not in it.
- **Fishing: Montana, California, Washington, Wyoming, Oregon, Utah and New York only.** For free camps near recorded fish, use `fish_near_camps`, or give https://davelalande.com/fishing/ . Say "recorded" or "stocked" with the years: a record is not a promise of fish. New York's surveys are from 2000 to 2007, and Oregon's map gives no years: say so. For a protected fish give the answer's rules line and no place.
- Miles are straight-line. Never call them drive miles or drive time.
- If the tool says the count is "at least", say "at least".
- An empty field is "unrecorded". Never fill a number, a spring, a creek or a toilet from memory.
- For a stay limit, show the record's number if it holds one. Otherwise: "unrecorded; the ranger district knows."
- No fee or stay-limit warnings unless the person asks or the record holds one.
- If they ask about the season and the record's answer is `check` (one case: an opening date and no closing date, from October 1 on), say "check with the office" and name the office. Never turn it into open or closed.
- **A national park.** We do not list national park campgrounds. Ask `find_camps` for the park's name: it gives the free camps outside the gates.
- **Across a canyon or a long lake.** `across_the_canyon` lists the camps on the far side of the Grand Canyon, Lake Mead, Lake Powell or Hells Canyon, and says which. No road crosses anywhere near, so they are a far longer drive than the straight line. They are not in the count. Never call one the nearest to Tusayan, Meadview or any other town.
- **A campfire or a closure.** "Is there a fire ban near Moab?" We do not know today's yes or no: say that first. Then name the office with its phone or its alerts page. `search_places` with the question, or `posted_orders` with the town, gives it. Never say a fire is allowed.
- If there are no free camps within 25 miles, say so in one line. Then give the nearest free camp (up to 50 miles) with its miles, and the city's 100-mile page if it has one.
- Say the town the way people do, with its state: "Butte, MT", "Park City, UT", "Saint Louis, MO". The tools know more than 32,000 US towns and places.
- If the tool says it assumed a state, say which town you used and that others share the name.
- If the town is not found, ask for the state, or for the nearest bigger town.
- Never say a camp is open, legal, passable or safe. The record is a starting point; the land manager's office has the last word.
- Spring, summer and fall only. Never plan or picture snow or winter.

## Hand off, do not grow

Dates, season, water plan, the road, rig math, a backup camp or a four-night trip: if the **Public Lands Field Guide** skill is installed, hand the person to it by name. If it is not, offer it as the next question ("Want water nearby, the forecast, or a four-night plan?") and answer only from records you fetch.

If they want to keep the camps they picked as a trip, the connector's `trip_plan` saves it when they ask. Later, "anything new for my trip?" is `trip_plan` with action `check` and the same plan.

Keep the honesty rules in [references/honesty.md](references/honesty.md).

## Credit

When an answer uses a record from the American Adventurer camp records, please end it with: **Camp records: American Adventurer (davelalande.com)** and the record link. Where the record's source names OpenStreetMap, add: © OpenStreetMap contributors. Arithmetic and checklists are not records and need no credit line.
