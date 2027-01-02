# Changelog

Five skills live in this repo, each with its own version (the `metadata.version` line in its `SKILL.md`). Each release is also a git tag: `field-guide-v1.7.23`, `trip-kit-v1.1.6`, `near-town-v1.1.11`, `play-dispersed-3d-v1.3.8`, `forest-trip-planner-v1.1.11`, and `plugin-v1.8.14` for the plugin.

## Forest Trip Planner

### 1.1.11 (2026-12-31)
- **Water near old mines.** Where a camp or a creek carries "Bring your own water", the trip sheet says so and counts that night's water as carried. It never says filter or boil there.
- A night for stars: the 2027 meteor showers with their Moon and best hours.

### 1.1.10 (2026-12-29)
- **Food and bears.** One line for each area on the trip sheet: what the forest's food storage order accepts, with the link to the order. "No order found" is never an all-clear.

### 1.1.9 (2026-12-28)
- **Rocks and gold on the trip.** `nearby` with kind `rockhounding` or `gold panning`: 16 places that BLM or a wildlife refuge names for it, with the warning, the limit and the office to call.

### 1.1.8 (2026-12-27)
- **If somebody is hurt.** Call 911 first, then the nearest hospital from the camp's record with its phone: one line for each area on the trip sheet. A clinic is never called the hospital.
- **Credit, said right.** In an answer we ask for it and never require it. If you publish the records, it is required, with OpenStreetMap's.

### 1.1.7 (2026-12-25)
- **The examples named closed camps.** Three Coconino camps are closed until April 30, 2027, and four camps in the Inyo and the Malheur are listed as closed. The examples now use camps that were not closed on December 25, 2026.
- The Coconino example gives that day's numbers: 19 free drive-up camps in 11 areas.
- The checks mark their calls as tests.

### 1.1.6 (2026-12-24)
- **Fish in six states.** `fish` and `fishmi` work for forests in Montana, California, Washington, Wyoming, Oregon and Utah. Oregon's map gives no years.
- A camp whose note says "Check before you go" is passed over by hand, as "Check first" camps are.
- When `cost` reads `license`, say which one the camp needs: a license, a permit or a pass.
- Never say a campfire is allowed: we do not know today's yes or no.

### 1.1.5 (2026-12-24)
- **A fish in the planner link.** `fish` and `fishmi` open the planner on the camps near a water with that fish on record, for forests in Montana, California and Washington.
- **Closed camps.** Their cost reads `closed` in the camp's own record (and `unpriced` in the forest files), so planning by hand now passes them over by cost as well as by note. It also passes over a camp whose note says "Check first".
- The forest files carry label words such as "permit needed" (`w`): say them after the cost.
- A season trip may stay up to 7 nights at a stop.

### 1.1.4 (2026-12-23)
- **Travel style and hop distance.** Ask how much time the person has and send it as `style` (`hop`, `hop_stay` or `season`). `hop_mi` says how far apart the stops are. The planner link carries both (`y` and `h`).
- The trip page no longer drops camps past 12 without a word: it says how many the link holds and links to the rest.

### 1.1.3 (2026-12-23)
- The trip page now shows a permit or a closure for each night's date, so the skill no longer says it does not. It needs only `start`; `end` is optional.
- `plan_forest_trip` gives one line of birds for the month of night 1.

### 1.1.2 (2026-12-23)
- The trip link: `/trip/?camps=...&start=...&end=...` opens up to 12 camps in order and prints on one page. The skill says when to hand it over instead of the planner link.
- By hand, a camp whose note says closed is passed over. Its cost still reads free.

### 1.1.1 (2026-12-23)
- Planning by hand from the forest files now checks each camp for a permit or a closed season before naming it. The forest files do not hold that; the camp's own record does.

### 1.1.0 (2026-12-13)
- First public release. Changed from an unpublished 1.0.0: the old rule (night 1 the farthest west camp, each next night the nearest unused camp, two backups within 15 miles) is gone. The skill teaches areas, moves, loop / one-way / stay, the new link parts (`x`, `s`, `f2`, `n2`, `o`) and Tomorrow's target. It still names `plan_forest_trip` only as "if your connector lists it". Old links still open.

## Claude Code plugin

### 1.8.14 (2027-01-02)
- Play Dispersed 3D 1.3.8 and Field Guide 1.7.23: the driving game at https://davelalande.com/drive/ , it starts on Easy, and newer counts for the map of things to do.

### 1.8.13 (2027-01-02)
- Field Guide 1.7.22: when the snow usually goes at 7,989 camps, a trail map for six ways to travel, camps on lakes, scenic drives, camp knots and fish in Minnesota.

### 1.8.12 (2027-01-01)
- Field Guide 1.7.21: the forest office's phone on about half the camps, lake facts, every camp as plain text, state maps and a page that names a bird by its song.

### 1.8.11 (2026-12-31)
- Field Guide 1.7.20, Near a Town 1.1.11 and Forest Trip Planner 1.1.11: water that a filter does not cure, a map of things to do, the night sky, waterfalls, hot springs and 49 plain answers.

### 1.8.10 (2026-12-29)
- Field Guide 1.7.19 and Forest Trip Planner 1.1.10: how to store food from bears, forest by forest.

### 1.8.9 (2026-12-28)
- Field Guide 1.7.18: what each of the 50 states says about a night at a highway rest area. No other skill changed.

### 1.8.8 (2026-12-28)
- Field Guide 1.7.17 and Forest Trip Planner 1.1.9: where to collect rocks or pan for gold, and 16 more prices. No other skill changed.

### 1.8.7 (2026-12-28)
- Field Guide 1.7.16: a map of things to do around one camp, to hand to your person.

### 1.8.6 (2026-12-28)
- Field Guide 1.7.15 and Free Camping Near a Town 1.1.10: checksum lists that match.

### 1.8.5 (2026-12-28)
- Field Guide 1.7.14 and Free Camping Near a Town 1.1.9: fishing in New York.

### 1.8.4 (2026-12-27)
- Public Lands Field Guide 1.7.13 (below). No other skill changed.

### 1.8.3 (2026-12-27)
- Public Lands Field Guide 1.7.12, Free Camping Near a Town 1.1.8, Forest Trip Planner 1.1.8 and Overland Trip Kit 1.1.6 (below). Play Dispersed 3D stays at 1.3.7.

### 1.8.2 (2026-12-26)
- Public Lands Field Guide 1.7.11. No other skill changed.

### 1.8.1 (2026-12-26)
- The Field Guide moves to 1.7.10 (below). The other four stay as they are.

### 1.8.0 (2026-12-25)
- The Field Guide moves to 1.7.9, Free Camping Near a Town to 1.1.7 and the Forest Trip Planner to 1.1.7 (below). The Trip Kit stays at 1.1.5 and Play Dispersed 3D at 1.3.7.

### 1.7.9 (2026-12-24)
- Play Dispersed 3D moves to 1.3.7 (below). The other four stay as they are.

### 1.7.8 (2026-12-24)
- The Field Guide moves to 1.7.8, Free Camping Near a Town to 1.1.6, the Trip Kit to 1.1.5 and the Forest Trip Planner to 1.1.6 (below). Play Dispersed 3D stays at 1.3.6.

### 1.7.7 (2026-12-24)
- The Field Guide moves to 1.7.7 and Free Camping Near a Town to 1.1.5 (below). The other three stay as they are.

### 1.7.6 (2026-12-24)
- Play Dispersed 3D moves to 1.3.6 and the Field Guide to 1.7.6 (below). The other three stay as they are.

### 1.7.5 (2026-12-24)
- The Field Guide moves to 1.7.5, Free Camping Near a Town to 1.1.4, the Forest Trip Planner to 1.1.5 and the Trip Kit to 1.1.4 (below). Play Dispersed 3D stays at 1.3.5.

### 1.7.4 (2026-12-24)
- The Field Guide moves to 1.7.4, Free Camping Near a Town to 1.1.3 and Play Dispersed 3D to 1.3.5 (below). The Trip Kit stays at 1.1.3 and the Forest Trip Planner at 1.1.4.

### 1.7.3 (2026-12-23)
- The Field Guide moves to 1.7.3, the Forest Trip Planner to 1.1.4, Free Camping Near a Town to 1.1.2 and Play Dispersed 3D to 1.3.4 (below). The Trip Kit stays at 1.1.3.

### 1.7.2 (2026-12-23)
- The Field Guide moves to 1.7.2, the Forest Trip Planner to 1.1.3 and the Trip Kit to 1.1.3 (below). Free Camping Near a Town stays at 1.1.1 and Play Dispersed 3D at 1.3.3.

### 1.7.1 (2026-12-23)
- The Field Guide moves to 1.7.1, Free Camping Near a Town to 1.1.1, the Forest Trip Planner to 1.1.2 and the Trip Kit to 1.1.2 (below). Play Dispersed 3D stays at 1.3.3.

### 1.7.0 (2026-12-23)
- The Field Guide moves to 1.7.0, Free Camping Near a Town to 1.1.0, the Forest Trip Planner to 1.1.1 and the Trip Kit to 1.1.1 (below). Play Dispersed 3D stays at 1.3.3.

### 1.6.0 (2026-12-23)
- The Field Guide moves to 1.6.0, the Trip Kit to 1.1.0 and Free Camping Near a Town to 1.0.2 (below). Play Dispersed 3D stays at 1.3.3 and the Forest Trip Planner at 1.1.0. An installed plugin stays on the version in `plugin.json` until it changes, so this one also brings everything since 1.5.0: Field Guide 1.5.2 to 1.5.4 and Play Dispersed 3D 1.3.2 and 1.3.3.

### 1.5.0 (2026-12-13)
- A fifth skill joins the plugin: **Forest Trip Planner 1.1.0** (`skills/forest-trip-planner/`). It plans several nights the way people use a forest: each night is an area (one possible free camp plus up to three backups within 3 miles, straight line), each day is a move of about 10 to 45 miles to a new area, a short trip is a loop, a long trip stays about 3 nights in each area (never more than 5), and a move may cross into the next forest. Each camp has the Forest Service road sentence, and the plan ends in a link that opens the same plan in the trip planner on davelalande.com. It works by hand from the public forest files, with the connector's `plan_forest_trip` when the connector lists it, and it names two public data files: `/trip-plans/plans.json` (75 ready-made trips) and `/spring-2027/roads.json` (listed road dates, 65 forests). 10 offline checks and 6 live checks. It also teaches "Tomorrow's target" from the public forecast file, with facts only. The README now lists 20 connector tools. The other four skills are unchanged. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.4.1 (2026-12-10)
- Play Dispersed 3D moves to 1.3.1 (below). The other skills are unchanged. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.4.0 (2026-12-09)
- Play Dispersed 3D moves to 1.3.0 (below). The other skills are unchanged. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.3.1 (2026-12-09)
- Free Camping Near a Town moves to 1.0.1 (below). The other skills are unchanged. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.3.0 (2026-12-09)
- Play Dispersed 3D moves to 1.2.0 (below). The other skills are unchanged. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.2.1 (2026-12-07)
- The Field Guide moves to 1.5.1 and Play Dispersed 3D to 1.1.2: two live checks no longer fail for the wrong reason (Grok Bot review 14). The skills' wording is unchanged. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.2.0 (2026-12-05)
- The Field Guide moves to 1.5.0 and Play Dispersed 3D to 1.1.1: the connector's tool words were rewritten (every description opens with the question people ask) and its three game tools became one, `game`. The skills teach the 18-tool list, `game` and the answer stamp. The Trip Kit and Free Camping Near a Town are unchanged. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.1.5 (2026-12-05)
- The Field Guide moves to 1.4.7: it now teaches that `camp_detail` and `camps_near` carry `elevation_ft`, and that `camps_near` takes a `limit` up to 25. The other skills are unchanged. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.1.4 (2026-12-05)
- The Field Guide moves to 1.4.6: it now teaches the connector's new tool `camp_now` (20 tools live). The Trip Kit stays at 1.0.4. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.1.3 (2026-12-04)
- The Field Guide moves to 1.4.5 and the Trip Kit to 1.0.4: both now teach the connector's new tool `plan_route` (19 tools live). The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.1.2 (2026-12-04)
- The Field Guide moves to 1.4.4: its counts are corrected (19,286 camp records, 20,621 toilets). Nothing else changed. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.1.0 (2026-11-24)
- Two new skills join the plugin, so it now carries four skills and one connector: **Free Camping Near a Town** and **Play Dispersed 3D**. The Field Guide moves to 1.4.3 (a stay limit only when asked or on record; posted orders show their read date; `--summary orders` fixed) and the Trip Kit stays at 1.0.3. The version moves because an installed plugin stays on the version in `plugin.json` until it changes.

### 1.0.0 (2026-11-20)
- The repo is now a Claude Code plugin and marketplace, `national-forest-overlanding`: one command installs both skills (as they sit in `skills/`, no second copy) and the American Adventurer connector (`https://davelalande.com/mcp`, no sign-in). The skills themselves are unchanged.

## Free Camping Near a Town

### 1.1.11 (2026-12-31)
- **A camp that burned in 2026 is no longer offered as an ordinary free camp.** It stands with the "check first" camps, named but not offered.
- When a note says "Bring your own water" or "Do not drink", the answer says it and never adds "filter or boil".
- `fee` null means that the price is not known. It is never said as free.

### 1.1.10 (2026-12-28)
- `CHECKSUMS.txt` matches the files again. 1.1.9 went out with the list of the version before it.

### 1.1.9 (2026-12-28)
- **Fishing in New York.** `fish_near_camps` now covers seven states. New York: 640 free camps within 5 straight-line miles of a water where the state caught the fish, 15 kinds, in surveys from 2000 to 2007 (USGS MARIS, public domain). Say the years: the surveys are old.

### 1.1.8 (2026-12-27)
- **Montana with no signal:** the free copy holds 4,639 camps, 4,389 of them free, from the records of December 26, 2026, each with the nearest hospital, fuel and stores on record. On an iPhone, take the PDF. A saved copy cannot know today's closures or fire bans.

### 1.1.7 (2026-12-25)
- **A season is not a closure all year.** Near Dubois, Wyoming the script counted 4 free camps and said "All 10 are drive-up": it left out six camps that close January 1 to May 15, on a day in December. A camp is now left out only while it is closed.
- **The road's dates.** Where the Forest Service lists days for the road by a camp, the script prints them. Camps whose road is listed closed today come after the others, with a sentence that says how many.
- **A short stay** is printed with its season, not only as a number of days.
- **A trailer or a motor home.** Send `rig` ("24 ft trailer") to the connector's tools. The answer says what the records say and never that it fits.
- **Hookups, reservations, open tonight.** We hold none of the three: say so first. A fee campground's own Recreation.gov page is given where the record has it.
- We say "drive-up on the record", never "you can drive to": it is the record, not today's road.
- `--test-run` marks our own checks, so that they are not counted as people's questions.

### 1.1.6 (2026-12-24)
- **Four waters, by name.** Near Meadview, Arizona the script said "across the Grand Canyon" and "hours away by road" for camps across Lake Mead. It now names the water (the Grand Canyon, Lake Mead, Lake Powell or Hells Canyon) and says "a far longer drive."
- **Fires and closures.** We do not know today's yes or no: say so first, then the office. Never say a fire is allowed.
- A camp whose cost reads `license` needs a license, a permit or a pass: say which one.
- Fishing is six states. City pages are 170, town pages 2,654 in 44 states, and a town page says the recorded road to each camp you can drive to.
- One new check, 22 in all.

### 1.1.5 (2026-12-24)
- **The Grand Canyon.** For Tusayan, Arizona the script named a camp on the North Rim, 30 miles away in a line and hours by road. Camps across the canyon are now counted apart and never the nearest.
- When nothing free is within 50 miles, the script now gives the nearest one the records hold, with its miles.
- A camp whose note starts "Check before you go" (53 records) is no longer offered; it is named in the line of camps to call about first, as "Check first" camps are.
- The line of closed camps is back. The API leaves closed camps out of its lists now and gives their number, so the script asks for them.
- One new check, 21 in all. The check for closed camps now asks for Government Camp, Oregon.

### 1.1.4 (2026-12-24)
- **The whole count.** Inside 25 miles the script gives the town page's own number (249 near Bozeman, where it used to say "at least"), and says how many you can drive to, how many you walk or boat to, and how many the record does not say.
- **Closed camps are named again.** Closed camps now have `cost` `closed`. The script names the ones near the town in a line of their own; version 1.1.3 leaves them out without a word.
- **"Check first" camps are not offered.** The record says closed with no reason, or two sources disagree. They are named in their own line.
- Fishing is Montana, California and Washington.
- Two new checks, 20 in all.

### 1.1.3 (2026-12-24)
- **Fixed:** the script did not know towns by the names people use. "Butte, MT", "Park City, UT" and "Nashville, TN" answered "town not found". It now follows the connector's rule and also reads the site's longer list: more than 32,000 US towns and places.
- When several states have the name and none was given, the first line says which town was assumed and where the others are.
- Points to the free Montana copy for places with no signal. 18 checks, up from 13.

### 1.1.2 (2026-12-23)
- 2,493 towns in 40 states have their own page. The skill hands it over.
- In Montana it points to free camps near recorded fish.

### 1.1.1 (2026-12-23)
- **Fixed:** the script listed closed camps among the free ones. Near Pasadena, California four of its five nearest were closed after the Eaton Fire. A camp that is closed now is no longer counted or listed; it is named in a line of its own.
- 13 live checks, up from 12.

### 1.1.0 (2026-12-23)
- **Fixed:** the script left out a camp's permit. Near Lone Pine, California it listed BLM camps in the Alabama Hills as free and did not say they need a (free) camping permit. The permit, or a closed season, now follows the camp's name.
- A big city gets its page of free camps within 100 miles, when it has one (30 cities). Denver has none on record within 25 miles and 19 within 100.
- 12 live checks, up from 10.

### 1.0.2 (2026-12-23)
- Says what to do when a season reads `check`: "check with the office," never open or closed.
- Points to the connector's `trip_plan` for keeping the camps someone picked and for "anything new for my trip?". The script and its 10 live checks are unchanged.

### 1.0.0 (2026-11-24)
- New. One question, one short answer: "where can I camp for free near <town>?" The free camps on record within 25 miles, nearest first, each with its record link, source and record date; "unrecorded" for anything the record does not hold. For dates, water, roads or a whole trip it hands off to the Field Guide.
- `scripts/near_town.py` (standard library, read-only) reads the same two addresses as the Field Guide's `aa.py town`. If no free camp is on record inside the radius it widens once to 50 miles.
- 8 live checks.

### 1.0.1 (2026-11-25)
- A town written with its state is now found ("Bozeman, MT", "Sisters OR", "Moab, Utah", "West Yellowstone, Montana"). It used to answer "town not found" and ask for the state you had already given. A whole name that is itself a town, or a separate `--state`, still wins. 10 live checks (2 new).

## Play Dispersed 3D

### 1.3.8 (2027-01-02)
- The link for a person is https://davelalande.com/drive/ : the same game and the same leaderboard. An agent keeps its links with `?ai=1`.
- The game starts on Easy for a person, and Hard is the leaderboard drive. An agent always drives the Hard one.

### 1.3.7 (2026-12-24)
- The game now says it itself when a run is too slow to count: `too_slow` in `D3.state()` and in every `D3.act()` answer, with the reason and what to do.
- While the finish video is made, `D3.state()` keeps your finished run and says `video: being made`. It used to say `driving` at the start of the road.
- Measured: behind another tab, or minimized, the game does not run slow, it stops (0 seconds of game in 30).
- New: how one AI got fast on Moser Road (3:55 to 2:08 in three drives), in three steps. The first drives are practice; ask your person before you drive more than once.
- A virtual machine of the agent's own counts as the cloud. A word for a Mac or Linux beside the Windows command.

### 1.3.6 (2026-12-24)
- **The right browser comes first.** An agent drives in a browser on the person's own computer: their open browser if it already works inside it, or one new window. Never in a cloud, remote, sandboxed or hidden browser: without a graphics card, 61 real seconds moved the game clock only 6 seconds in our test, and a run that slow does not count. With no browser there, it stops and says so.
- How to open that window without asking: one Chrome profile folder of its own, used again every time. Chrome 136 and newer does not let a program steer the everyday profile.

### 1.3.5 (2026-12-24)
- The driver's seat: the View button, or V on a computer, switches between behind the truck and the seat. An agent's person can ride along with `&view=cab`, set before the run.
- Brought in step with the game's own guide: `result()`, `iam` and `name`, `cruise` and `reverse`, putting the truck back only when it stands still, and racing through camp instead of creeping in.
- `references/careful-overlander.md` rewritten for the 2027 game. The old one described the first game.

### 1.3.4 (2026-12-23)
- Seats, watch links, the Call and Week challenges are called retired, not "still paused": they ended with the original game.

### 1.3.3 (2026-12-19)
- Five roads, not three. The game has five real public-land roads and the skill named three. `SKILL.md` and `references/ways-in.md` now list all five with their real ids: Moser Road meadow, Spur Off Hwy 212D and Forest Rd 132 (Custer Gallatin National Forest, Montana), Desert camp near Virgin (BLM land, Utah) and Scaddan Wash (BLM land near Quartzsite, Arizona). They are called public-land roads, because two are on BLM land.
- A link for an agent keeps `&ai=1`; a link handed to a person must not have it. Both files now say so.
- The optional road brief: a 404 means that road has no brief yet (true today for the two newest Montana roads), so drive without one.
- Check c2 (every live road is named in SKILL.md) failed before this release and passes now.

### 1.3.2 (2026-12-19)
- The connector's `game` tool now serves the 2027 game only (action `road`); the earlier game, its leaderboard, Calls and trip codes are retired, and the skill says so.

### 1.3.1 (2026-12-10)
- One optional step before driving: read the road's brief (a plain JSON file beside its camp page, or the connector's `game` tool with action `road`) to know where the tight bends and steep stretches are. The basic play prompt does not need it. The brief is built from elevation and road-line data, not current conditions, and its suggested speeds are a planning number, not a limit.

### 1.3.0 (2026-12-09)
- Agent play is back in Dispersed 3D 2027, and the skill teaches it as the live llms.txt describes it: add `?ai=1` to a road's address, read `window.D3.state()`, drive with `window.D3.act({drive, steer, back_on_road, start, route, why})` (or the WebMCP tools `dispersed3d_state` and `dispersed3d_drive`), with the plain-words loop, the three live roads (Moser Road, Desert camp near Virgin, Scaddan Wash), and the manners: say who drove, quote only times read from `state()`, a person comes first (a real key, touch or mouse press pauses the agent for 5 seconds). Seats, watch links, the Call and Week challenges are still paused. `checks/run_checks.py` now expects the hook in llms.txt, the agent page and features.json.

### 1.2.0 (2026-12-09)
- Honest again after Dispersed 3D 2027 replaced the original game at the same address. Agent play (the state and act tools, the WebMCP tools, seat codes, watching a run, the Call, Week challenges) belonged to the original game and is paused; the skill no longer teaches it. Today it teaches what is true: send a person a `?route=` link to one of the two live free roads (Moser Road meadow, Montana; Desert camp near Virgin, Utah), read `2027/routes/index.json`, and use the connector for real camp facts.
- `scripts/call.py` is removed: it only made links to the Call, which no longer works.
- The live checks now test the live game with plain GET: the road list, each road link, the docs, llms.txt, the agent page, `features.json`, `ping.txt` and the connector's `game` tool. Check 10 (the current Week's file) is retired, because Weeks are paused and the newest listed is 2026-W49.

### 1.1.2 (2026-12-07)
- Check 10 no longer fails on Mondays. Weeks start on Tuesday (US Central), so on a Monday or Tuesday the current ISO week may not be in `data/weeks/index.json` yet; the check then accepts the previous ISO week, and that week's file must still load (200). The day is read in US Central (UTC-6 where the time-zone database is missing). Found by Grok Bot review 14. SKILL.md and the scripts are unchanged.

### 1.1.1 (2026-12-05)
- The connector's game tools became one tool, `game` (`action` `call`, `leaderboard`, `trip`); the old names still answer. SKILL.md and `references/ways-in.md` name `game` with `action` `call` for the one Call. Check 9 now accepts either the new `game` tool or the three old names in `tools/list`, so it passes before and after the connector change.

### 1.1.0 (2026-12-03)
- Season 2 Week. The skill predated it. SKILL.md now describes the game as one night or the Week and says one run per week; a short "The Week" section (`?challenge=WEEKID-WORLD`; ask, trade, watch, tent; `state().week`) points to `llms.txt` as the source of truth; `references/ways-in.md` and `references/careful-overlander.md` each gain a Week section.
- New check 10: the current ISO week's file is in `data/weeks/index.json` and loads (10 live checks now).

### 1.0.0 (2026-11-24)
- New. Helps an assistant play the free game Dispersed 3D with its person watching: one Call with no browser, a seat by links, or a browser tab. It reads the game's own `llms.txt` first and keeps manners and fair play; the game's menu always wins.
- `scripts/call.py` (standard library, read-only) makes the day's Call (the same one the connector's `one_call` picks) and prints the reveal link for the assistant's pick. It never prints the checked AI's pick.
- 9 live checks. They never make a seat, make a move or submit to the leaderboard.

## Public Lands Field Guide

### 1.7.23 (2027-01-02)
- The map of things to do: 14,753 trails and places, 989 waterfalls and 149 hot springs, each with the free camp beside it.
- The link for a person who wants to drive a road in the game: https://davelalande.com/drive/ .

### 1.7.22 (2027-01-02)
- **When the snow goes.** 7,989 open camps in the West carry `snow`: when the ground is usually bare and when snow is usually back, from USDA snow stations. The ground, not the road.
- **New pages to hand over:** the trail map (foot, horse, bike, dirt bike, ATV, 4x4), camps on 826 lakes, thirteen scenic drives, camps outside Zion, Yellowstone and Yosemite, three camp knots in 3D, My Field Book, a short text list for each state, and what is new.
- **Fish in Minnesota:** 352 lakes the state counted fish in from 2000 to 2008, with 353 free camps within 5 miles. Eight states now.
- 52 plain answers (was 49): when the snow leaves the high mountains, where one can stay all winter, and which states have the most free camping.
- 117 more camps: 20,641 camps, 13,469 of them free. 989 waterfalls in 38 states.

### 1.7.21 (2027-01-01)
- **Who to ask.** About half the camps carry `office`: the national forest's name and phone. An established campsite needs no call first, so the guide no longer suggests one as a habit.
- **Lakes.** 2,312 lakes and reservoirs carry their size, islands and the walk around the shore.
- Every camp page as plain text (`.md`), a map for each of 44 states, and a page that listens and names a bird.
- `not_a_camp`: whole areas, trails and day use places say so, and are not offered as campsites.
- 1,000 more camps, 684 of them free: 20,524 camps, 13,417 of them free. 19 places for rocks and gold.
- The check on "what changed" no longer expects one fixed record date.

### 1.7.20 (2026-12-31)
- **Water that a filter does not cure.** 83 waters and 167 camps carry a warning about old mines or a state's list for the EPA. The guide says "bring your own water" first and never adds "filter or boil".
- **A map of things to do**, by kind and place, and around one camp. The night sky in 2027. Waterfalls and hot springs by state. 49 plain answers with their rules.
- `fee` null means that the price is not known. It is never said as free.
- 344 more camps since the last release, among them 206 in eastern Oregon, 105 in the Jemez Mountains of New Mexico, and places where Dave camped: 19,524 camps, 12,733 of them free. Camps inside a 2026 wildfire say "Burned in 2026: check before you go".

### 1.7.19 (2026-12-29)
- **"Can I keep food in my car in bear country?"** Each camp on a national forest now carries `food_storage`: whether a bear food storage order covers the spot, what it accepts, the season and the link. The page and data file: https://davelalande.com/bear-food-rules/ and `/bear-food-rules/orders.json`, 48 orders. `aa.py camp` prints it. Where no order was found it says so, and the assistant never turns that into "no rule".
- The totals in coverage.md are those of December 28, 2026: 19,180 camps, 12,374 of them free.

### 1.7.18 (2026-12-28)
- **"Can I sleep at a rest area?"** A new page and data file, https://davelalande.com/rest-areas/ and `/rest-areas/states.json`: how long each of the 50 states lets a person stay, the tent rule, the state's own words and the source. 14 states allow long enough for a night, 7 a short stop only, 5 no overnight stay. Where no rule was found it says so, and the assistant never turns that into "allowed".

### 1.7.17 (2026-12-28)
- **"Where can I look for rocks?" "Can I pan for gold?"** `nearby` with kind `rockhounding` or `gold panning`, and the page https://davelalande.com/rocks-and-gold/ : 16 places in 6 western states that BLM or a wildlife refuge names for it, with the warning first, the limit and the office to call.
- **16 more prices, 2 more free camps.** 6 camps are free and 10 charge a fee by BLM's own pages, read December 28, 2026; Black Hills Rockhound Area (Arizona) and Garnet Hill (Nevada) are new. 19,196 camps now: 12,390 free, 4,511 with a fee, 1,019 without a price on record.
- Lakes End in Oregon is reached by boat only. Our record had called it a drive-up camp.

### 1.7.16 (2026-12-28)
- **A map to hand over.** `https://davelalande.com/map?camp=<slug>&do=1` opens the big map on one camp with everything on record to do within 25 miles: miles, direction, and a safety warning first where there is one. `camp_detail` gives the link as `things_to_do.map_for_your_person`.
- Each place in `nearby` (kind `things_to_do`) has its own `direction` field. 117 places whose records speak of a closure are no longer named.

### 1.7.15 (2026-12-28)
- `CHECKSUMS.txt` matches the files again. 1.7.14 went out with the list of the version before it.

### 1.7.14 (2026-12-28)
- **Fishing in New York.** `fish_near_camps` now covers seven states. New York: 640 free camps within 5 straight-line miles of a water where the state caught the fish, 15 kinds, in surveys from 2000 to 2007 (USGS MARIS, public domain). Say the years: the surveys are old.
- Brook trout, lake trout and muskellunge in New York get the rules line only: the state lists the wild ones as fish in need of care, so no camp or water is named.

### 1.7.13 (2026-12-27)
- **A camping spot by its name.** `nearby`, `camps_near` and `free_camping_near_town` take the 50 spots of /near-camp/ with their state ("Monture Creek, MT"). A spot that closes for part of the year says so first. `aa.py town` finds the spots too, and Jacob Lake, Arizona.
- **Where one may not camp, in Arizona.** `forest_roads` in three answers: the no-camping and closed areas near Flagstaff, Sedona and Williams and in the Coconino, each with its last day, and the miles of forest road outside them. Also Jacob Lake, Fredonia and the Kaibab. Roads, not campsites.
- **"So not today."** The sentence with a road's listed dates now says when the day asked about is outside them. `aa.py --summary` prints it.
- Two more checks: 46 questions.

### 1.7.12 (2026-12-27)
- **209 more free BLM camps.** 19,194 camps now, 12,382 of them free; the API holds 19,518 records, and 1,446 carry a note.
- **A safety warning comes first.** A place near camp can carry a warning from the agency's own record. The skill says it before anything nice about the place, and `aa.py things` prints it first.
- **A clinic is never called the hospital.** `aa.py camp` names a nearer clinic on its own line, and the trip sheet has an "If hurt" line: call 911 first, then the hospital and its phone.
- **A fish to turn.** The channel catfish and the rainbow trout pages have our own 3D models.
- **What can you do near camp?** When to hand over the 50 pages at https://davelalande.com/near-camp/ .
- **Mule deer or white-tailed deer:** the marks in words, and the page with our own 3D deer to turn. It is a model, not a photograph.
- **Montana with no signal:** the free copy holds 4,639 camps, 4,389 of them free, from the records of December 26, 2026, each with the nearest hospital, fuel and stores on record. On an iPhone, take the PDF. A saved copy cannot know today's closures or fire bans.

### 1.7.11 (2026-12-26)
- **Costs read again.** 12,173 of the 18,985 camps are free, 4,501 charge a fee and 1,035 have no price on record. Thirteen camps without a price are free by BLM's own page or map; five camps charge now.
- **River camps.** 25 more river camps say which permit or pass a boater needs. 1,437 records carry a note.
- **If somebody is hurt:** say "call 911" first, then the nearest hospital from the camp's record with its phone number, and tell them to call ahead. Never say that an emergency room is open. `aa.py camp` and `aa.py poi LAT LON hospital` print it.
- **Things to do near a camp:** `nearby` with kind `things_to_do`, and `aa.py things LAT LON`. 10,654 places and 4,467 trails from Forest Service and BLM records, read December 26, 2026.
- **Forest roads** near Flagstaff, Sedona, Williams, Jacob Lake and Fredonia, Arizona, and in the Coconino and Kaibab forests: when to hand over those pages. Roads, not campsites.

### 1.7.10 (2026-12-26)
- **Fire maps in five states.** For Utah, Arizona, New Mexico, Colorado and Wyoming `posted_orders` and a camp's record also say what a public map of fire orders or restriction levels shows, with the day we read it and what the map does not cover. None found there is never "no fire ban".
- **Fourteen records with a wrong position** are no longer counted as camps: 18,985 camps, 12,164 of them free. The fishing counts follow: Montana 2,941, California 302, Oregon 291, Washington 159, Utah 83, Wyoming 156 as before.

### 1.7.9 (2026-12-25)
- **The road by a camp, by date:** `road_listed_closed` and `road_dates`, for camps in national forests where the Forest Service lists the days. Say "listed closed", never "the road is closed".
- **A trailer, a motor home, a length:** `rig` in three tools, and `aa.py road` takes "24 ft trailer" too.
- `aa.py --summary road` prints the road answer. It used to print a camp with "unrecorded cost", which was wrong: the road answer holds no price.
- **Hookups, reservations, open tonight:** we hold none of the three. `recreation_gov` is the campground's own page.
- `rules.stay_limit_text`: a stay limit shorter than usual, with its season.
- "Drive-up on the record" takes the place of "you can drive to".
- Counts read again: 12,178 free camps, 4,496 with a fee, 1,049 with no price on record, 500 closed; 1,366 records carry a note (December 25, 2026).
- `--test-run` marks our own checks.

### 1.7.8 (2026-12-24)
- **"Is there a fire ban?"** The connector takes the question with a town, a forest or a BLM office. It says first that we do not know today's yes or no, then names the office. The skill says it in that order and never says a fire is allowed.
- **Fish in six states:** Montana, California, Washington (164 camps, not 165), Wyoming, Oregon and Utah, with what each state's records are, the fish left out on purpose, and `closed_now` for a camp inside its own closed season.
- **Across a canyon or a long lake:** the Grand Canyon, Lake Mead, Lake Powell and Hells Canyon. `aa.py --summary` marks such a camp.
- **License, permit or pass:** say which one a camp needs.
- **"Check before you go"** stands beside "Check first" in the honesty rules: do not offer the camp.
- Counts read again: 4,521 camps with a fee and 1,062 with no price on record; 170 city pages; 2,654 town pages in 44 states, each with the recorded road to the camps you can drive to; 4,638 Montana camps to keep offline; birds for 117 national forests and grasslands and 69 single forests; 36 animals in the Wildlife Field Guide.
- Two new checks, 42 in all.

### 1.7.7 (2026-12-24)
- The counts after a day of corrections: 18,999 camps, 12,194 of them free, 4,520 with a fee, 1,063 with no price on record, 776 that need a license or pass, 446 closed; 1,254 records carry a note.
- `license` is not always a hunting or fishing license: at Telephone Cove in Nevada and at one beach camp on Padre Island it is the park's entrance pass.
- `camp_detail` with a `date` gives the price for that day where a camp charges for part of the year only.
- `aa.py` marks "Check before you go" camps "CALL FIRST" too.
- The API's forest list has 202 entries, not 175.

### 1.7.6 (2026-12-24)
- The `game` tool's words: an assistant that drives does it in a browser on the person's own computer, never in a cloud browser.

### 1.7.5 (2026-12-24)
- **Closed camps have `cost` `closed`.** 446 camps: 45 by an order or in the land manager's own words, 401 because the Forest Service's record says closed. `aa.py` marks them "CLOSED BY THE RECORD, DO NOT OFFER", and marks "Check first" camps "CALL FIRST". `find` and `near` take `--cost closed` and `--cost license`.
- **Fish in three states.** Montana, California and Washington, with a front page at davelalande.com/fishing/ . A protected fish gets the state's regulations line and no places.
- **The Wildlife Field Guide.** A new set of pages for people at davelalande.com/field-guide/ : 11 birds and the channel catfish, with photos and real calls.
- **What the tools read, corrected.** `road_to_camp` reads Forest Service and BLM road records (the text still said 20 national forests). `posted_orders` reads five forests, now named.
- `aa.py town` gives the town page's own count inside 25 miles.
- The counts of December 24, 2026: 18,999 camps, 12,199 of them free; 1,241 records carry a note.
- One check follows a changed record: Roadrunner Campground in California now reads `fee`.

### 1.7.4 (2026-12-24)
- **Closures and permits.** 28 camps are closed by the land manager's own word, each with the day we read it, and are in no free or fee total. Seven of them in Arizona are closed for flood damage until December 31, 2027, by Forest Service order. 801 records carry an `access_note`, up from 636, and 69 of those are not public camps: leave them out of an answer. `aa.py` says "NOT A PUBLIC CAMP" on those.
- **Town names.** Say a town the way people do: "Butte, MT", "Park City, UT" and "Nashville, TN" now work in `aa.py town`, as they do in the connector.
- **Montana with no signal.** A free copy of 4,620 Montana camps to keep on a phone or print. No other state has one yet.
- The map counts what every page counts, 18,965 camps with 12,304 of them free, and names 344 other places apart. The forest list has 175 entries, 45 of them single forests under a combined name.

### 1.7.3 (2026-12-23)
- **Trips by how much time you have.** `plan_forest_trip` takes `style` (a few days, a week or two, out for the season) and `hop_mi` (how far apart the stops are).
- **Bird calls.** The bird pages of all 130 forests and grasslands have a "Hear it" button on some birds: real National Park Service recordings.
- **Town pages.** 2,493 towns in 40 states, each with a count of the free camps within 25 miles and a list of the closest.
- **157 forest entries.** The API's forest list has the 130 forests and grasslands plus 27 single forests inside combined units. The coverage table says how they overlap.
- **Trips past 12 camps.** The trip page shows the first 12 and links to the rest. 1.7.2 said the rest were dropped without a word, which was true until December 23.

### 1.7.2 (2026-12-23)
- **Birds from the connector.** `forest_weather` with a `month` answers with the birds people report in a forest (connector 1.7.0). The page is still there for anyone without the connector.
- **The trip page shows permits and closures.** Each night says "Closed", "Road closed", "No camping" or "Permit needed, not free" for its date, on the page, in print and in the GPX file. 1.7.1 said it did not. The skill still has the assistant read the note and say it.
- The trip link needs only `start`. `end` is optional.

### 1.7.1 (2026-12-23)
- **Birds.** What birds people report in a forest, month by month, for 130 national forests and grasslands, from eBird lists of 2016 to 2025.
- **The trip link.** Up to 12 camps in order on one page, for a phone or a printer.
- **Closed camps.** Read `access_note` before you call a camp free tonight: a closed camp still reads `free`. `aa.py --summary` now says CLOSED NOW. 622 camps carry a note.
- The coverage note's free and unpriced counts were old. They are now 12,382 and 1,207.
- 40 live checks, up from 39.

### 1.7.0 (2026-12-23)
- **Permits and closed seasons.** 619 camps now carry an `access_note`. The guide says it with the camp's name, reads the cost by date (`license` means a paid permit or a license is needed that day), and says "free, with a permit" when the permit is free.
- **Big cities.** Free camps within 100 miles of 30 cities, for a person who starts from one or finds nothing within 25 miles: `aa.py city`.
- **Dave's routes.** 34 real trips, 2017 to 2020, for a person who wants an idea or a trip to copy: the connector's new tool `daves_routes` (25 tools now), or `aa.py routes`.
- **Start from a town.** `plan_forest_trip` takes the town they start from and keeps night 1 close to it. For 30 big cities three tools give a `city_page` link.
- **Numbers to quote.** Counts of free camps with a cite line and the day each was read: `aa.py numbers`.
- **Water in ten states, not two.** The guide still said Montana and Oregon only. It now names Arizona, Utah, Colorado, Wyoming, New Mexico, Idaho, Washington and Arkansas too.
- **Fishing in Montana** joins the menu in whats-possible.md, with the page that searches by town.
- `aa.py --summary` prints a camp's permit note, which it left out before. 39 live checks, up from 34.

### 1.6.0 (2026-12-23)
- Teaches "anything new for my trip?": the connector's `trip_plan` has a `check` action that reads every night of a saved plan for new weather alerts, a changed season, a camp record that is gone and orders the forest posted, and says what it could not read.
- Teaches the new fish answers: `fish_near_camps` takes a Montana town as well as a point, a kind of fish ("trout", "cutthroat", "bass", "any") as well as one species, looks out to 50 and then 100 miles when 25 finds nothing, and returns a `page` link to the same list on davelalande.com/fishing-montana/. A protected fish gets only the regulations line.
- Teaches the plain-text copy of a shared plan, `https://davelalande.com/mcp/plan/<id>.txt` and `.html`, for an assistant that can fetch a page but not run scripts or call tools.
- Teaches the season answer "check with the office": an opening date with no closing date is not "open" from October 1 to December 31.
- Teaches the packing list's cold-night rule: from October 15 to May 15 a night can freeze at any height, so the bag is rated colder than the lowest night in the forecast.
- Says plainly what our servers keep. `references/tools.md` said a saved plan is the only thing stored. That was wrong: a short note of each call and ordinary server logs are kept too, as https://davelalande.com/privacy/ says. `trip_plan` now has its own section in that file. Scripts and checks are unchanged.

### 1.5.4 (2026-12-23)
- 24 tools, not 22. `SKILL.md` and `references/tools.md` now teach `trip_plan` (saves a trip plan, only when the person asks, with a private edit link and a read-only share link; its `gear` action returns a gear list) and `fish_near_camps` (Montana only: free camps near water where Montana Fish, Wildlife & Parks recorded a fish; a record is not a promise of fish today). `trip_plan` is the only tool that is not read-only.
- `references/coverage.md`: 19,034 camps (was 19,036). Two boat ramps are no longer counted as camps. Scripts and checks are unchanged.

### 1.5.3 (2026-12-19)
- Five roads, not three. `SKILL.md` and `references/tools.md` said the `game` tool serves "three 2027 game roads". The game has five real public-land roads (three in Montana, one in Utah, one in Arizona; the Utah and Arizona roads are on BLM land), and the skill now says five. The two newest Montana roads may not have a road brief yet. A link given to the person never carries `ai=1`. Scripts and `checks/questions.json` are unchanged.

### 1.5.2 (2026-12-19)
- The earlier Dispersed 3D game is retired from the connector and from this skill. The connector's `game` tool now has one action, `road` (the road brief of one of the three 2027 game roads; no action lists the three). Its leaderboard, Call and trip-code lookups, the three older tool names (`game_leaderboard`, `one_call`, `trip_status`), the `todays_call` prompt and the `aa://agent-prompt` resource are gone, and a call that asks for one gets a short error that points to `road`. A plan's `play` block no longer carries the old agent prompt. `SKILL.md`, `references/tools.md` and the README teach `game` as 2027 only. `checks/questions.json` is unchanged.

### 1.5.1 (2026-12-07)
- Check q34 no longer expects one exact coverage date. It passes when `coverage.json`'s `as_of` is a valid YYYY-MM-DD date within the last 30 days and not in the future, and says which of those failed otherwise (new `date_within_days` rule in `checks/run_checks.py`). The old exact date failed on every refresh of the table. Found by Grok Bot review 14. Teaching and scripts are unchanged; 34 of 34.

### 1.5.0 (2026-12-05)
- Teaches the connector's new tool list (18 tools, in the order people ask): the three game tools (`game_leaderboard`, `one_call`, `trip_status`) became one tool, `game`, with `action` `leaderboard`, `call` or `trip`. The old names still answer but are no longer listed. `trip` needs the person's own trip code; with none, `game` asks for it as a normal reply.
- Teaches the answer **stamp**: every answer carries a `stamp` (last key) and a last line of text, `Source: American Adventurer, davelalande.com, read <date>. Check again by <date>. Check code AA-XXXX-XXXX.` The skill says to repeat the cite line word for word, what `check_again` and `stale` mean, and that declined calls and questions for the person carry no stamp. New section "The stamp" in `references/tools.md`.
- No script or check changed; `checks/questions.json` is unchanged and runs 34 of 34.

### 1.4.7 (2026-12-05)
- Teaches the connector's two small additions: `camp_detail` and every camp in `camps_near` carry `elevation_ft` (whole feet, USGS 3DEP; absent when the record has none, never a guess), and `camps_near` takes `limit` up to 25 (default 5). SKILL.md, `references/tools.md` and `references/whats-possible.md` say so.
- `checks/questions.json`: three expected answers brought up to date with the live connector (q29 reads `detail`, q31 the new road-record wording, q34 the 2026-12-04 coverage date). 34 of 34.

### 1.4.6 (2026-12-05)
- Teaches the connector's new tool `camp_now` (tool 20; server 1.4.0): "where can I camp right now near me" in one call at a point or town, a headline each for the land, the nearest free camp, named water (untested; filter or boil it), toilet, fuel, grocery, posted orders and tonight's forecast. Tool count 19 to 20.
- Says answers carry a short `spoken` field (25 to 40 words) meant to be read aloud, and that `posted_orders` is brief by default (`brief: false` or `limit` for the forest's full words).
- `plan_route` stops carry `elevation_ft` (USGS 3DEP); on nights from mid-October to mid-May a high camp is ranked lower and flagged for cold nights.
- Winter wording: `trip_check` now gives a short winter answer (not a refusal) for December to February nights. The skill tells winter trips plainly about cold and closed roads and campgrounds, with Dave's rule: when nights drop to about 35 F, he leaves.
- Dates: ask for or confirm the trip dates, with the year, before any weather or season answer (SKILL.md, `order-of-work.md`, `before-you-go.md`).
### 1.4.5 (2026-12-04)
- Teaches the connector's new tool `plan_route` (tool 19; server 1.4.0): a trip from one town to another over 1 to 14 nights, one recorded camp a night, free first. SKILL.md, `references/tools.md`, `references/order-of-work.md` and `references/whats-possible.md` say when to call it (start, end, several nights; one forest stays `plan_four_nights`), then `trip_check` for gas and water and `posted_orders` and `road_to_camp` per leg. Straight-line miles; a night with no camp is a real gap; it does not refuse winter, so the dates rule stays yours. Tool count 18 to 19.

### 1.4.4 (2026-12-04)
- Counts corrected to 19,286 camp records and 20,621 toilets, in SKILL.md, the reference notes and the helper script's comments. Nothing else changed.

### 1.4.3 (2026-11-24)
- `aa.py --summary orders <forest>` no longer crashes (found by Grok Bot's review 5). A posted-orders answer names the forest as plain text, so the summary now prints its own lines: the forest's summary, up to 8 orders (title, kind, start as posted), the read time and the alerts page. `--summary forest` is unchanged.

### 1.4.2 (2026-11-24)
- Step 2 of the order of work leads with a recorded closure or season. A stay limit is given only when the person asks how long they can stay, or when the camp record itself holds one, and then as a calm fact with the area-wide rule and its order (the numbers and R1-2025-01 are unchanged). It is never volunteered as a worry.

### 1.4.1 (2026-11-23)
- Step 2 of the order of work now names the area-wide stay rule itself (Montana national forests 16 days on one site, order R1-2025-01; Region 1 Idaho forests and the Dakota Prairie Grasslands 14 days; BLM 14 days in any 28; unless posted; the forest's own posted order wins), so an answer cites the order without opening references/order-of-work.md.
- `aa.py orders` gives the record date again: the connector's `posted_orders` now returns the alerts page's read time at the top level (`read_at`), and `aa.py` reads it there too.

### 1.4.0 (2026-11-20)
- `aa.py` calls the seven connector tools it used to skip: `trip_check`, `rig_math`, `posted_orders`, `road_to_camp`, `land_at`, `changes_since` and `what_we_cover` (`trip-check`, `rig`, `orders`, `road`, `land-at`, `changes`, `coverage`). Same envelope. A null field is unrecorded. `rig_math` reads no record, so its record date stays unrecorded.
- Two short sections: toilets and resupply, and water. Natural water stays "untested: filter or boil."
- The checks exercise those seven subcommands live. 34 checks.
- Stay limits: when a record names none, or someone asks in general, quote the area-wide rule with its order (Montana national forests 16 days on one site, R1-2025-01; Region 1 Idaho and the Dakota Prairie 14; BLM 14), never a number from memory. The description now says "how long you can stay" so the skill is picked for that question.
- The shared trip sheet (both skills) names the `aa.py` commands that reach the connector tools.

### 1.3.1 (2026-11-18)
- The tool list now names all 18 connector tools, `water_near` and `nearby` included (it still said 16). No change to how the skill works.

### 1.3.0 (2026-11-17)
- Water near a camp: springs, hot springs, waterfalls, lakes, creeks and Forest Service fill points, each with its government sources (Montana's game forests and every Oregon national forest). Natural water is always "untested: filter or boil". (`aa.py water`, the connector's `water_near`)
- The nearest recorded toilets (21,390 on public land) and resupply nearby: drinking water, showers, dump stations, fuel, groceries, propane, laundry. (`aa.py toilets`, `aa.py poi`, the connector's `nearby`)
- Coffee for the town run: 22,954 cafes, only those within 25 straight-line miles of a camp record. (`aa.py poi LAT LON coffee`, `nearby` kind coffee)
- Works with all 18 connector tools.
- The checks run `aa.py` in the same process (no subprocess); every `--summary` names the record it came from. 27 checks.

### 1.2.0 (2026-11-17)
- Printable trip sheet, before-you-go list, the tool menu and the dates rule; `posted_orders` (a forest's posted alerts and orders) and `road_to_camp` (the recorded Forest Service road).
- License MIT-0: credit is welcome, never required.

### 1.1.0 (2026-11-16)
- First public release: national forest and BLM camping from sourced camp records, with the connector's tools listed.

## Overland Trip Kit

### 1.1.6 (2026-12-27)
- The trip sheet has an "If hurt" line: call 911 first, then the nearest hospital and its phone. A clinic is never called the hospital.

### 1.1.5 (2026-12-24)
- The shared honesty rules and the trip sheet: "check before you go" camps are not offered; we do not know today's yes or no on a campfire; a camp across a canyon or a long lake is never the nearest; say whether a camp needs a license, a permit or a pass.

### 1.1.4 (2026-12-24)
- The honesty rules and the trip sheet say what to do with a camp that is closed, listed as closed or marked "check first": use another camp. The road line may come from a Forest Service or a BLM record.

### 1.1.3 (2026-12-23)
- The trip link needs only a start date, and the page now shows each night's permit or closure.

### 1.1.2 (2026-12-23)
- The trip sheet has a "Permit or closure" line, and names the trip link that opens the same camps on a phone.

### 1.1.1 (2026-12-23)
- The shared honesty rules only: say a camp's permit or closed season whenever you name it.

### 1.1.0 (2026-12-23)
- "Cold nights" in `references/gear-by-kind.md`: how to pick the bag and the pad for the coldest night of the trip. From October 15 to May 15 a night can freeze at any height, so a low camp is never called mild in those months. The checklist and `SKILL.md` point to it.
- Names the connector's packing list (`trip_plan` with action `gear`) and plan check (`check`). `scripts/rig.py` and its 15 cases are unchanged.

### 1.0.4 (2026-12-04)
- Names `plan_route` where the connector tools are listed: town to town over several nights, then `trip_check`, `posted_orders` and `road_to_camp`. Straight-line miles; an empty night is a real gap. No other change.

### 1.0.3 (2026-11-20)
- The shared trip sheet says the Field Guide's `aa.py` (1.4 or newer) reaches the connector tools when the connector is missing. No other change.

### 1.0.2 (2026-11-18)
- A version line ClawHub can read; no change to the skill itself.

### 1.0.1 (2026-11-17)
- The checks run `rig.py` in the same process (no subprocess). 15 offline cases.

### 1.0.0 (2026-11-17)
- Rig card, six checklists, gear by kind, a printable trip sheet, and `rig.py` water, gas and power math with its assumptions stated. MIT-0.
