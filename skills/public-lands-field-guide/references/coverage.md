# Coverage: what we hold and what we do not

**Fetch the live table first: https://davelalande.com/coverage.json**
(It is live. If you cannot read it, use the dated copy below and say it is dated.)

This is a dated copy, written 2026-11-11. Counts are from the live API that day (data built 2026-09-24), except where a row gives its own date. The job list and the "gap" column come from the design notes of 2026-11-10 and are not yet confirmed by our own table.

| Job | What we hold today | Count (live API, 2026-11-11) | Gap, and who to ask |
|---|---|---|---|
| Pick a place | Camp records on national forest, BLM and some state and other public land | 18,999 camps, 12,194 of them free and 446 of them closed. The API holds 19,309 records: those camps, plus 310 places we do not count as camps, such as trailheads and day-use areas, 77 of them records that turned out not to be public camps. The map counts the same way and says so on each of the 310 pins (read December 24, 2026). 130 forests and grasslands. The API's forest list, `/api/forests`, has 202 entries: those 130, plus 72 single forests that the Forest Service manages under a combined name, such as the Pisgah (read December 24, 2026). Their camps are in both, so never add the two up. | National parks are out by design. State lands are named only. |
| Where can I go (any point) | `land_at` (live 2026-11-11), national forests and BLM land: the Forest Service unit and ranger district, or the BLM field office, by the record. Elsewhere it names no manager. | any point | The ranger district it names; elsewhere the managing office |
| Who manages it | Per camp: `land_manager` and forest | per camp | Edges and private parcels inside a forest are not in the records |
| Cost | A verdict: free, fee, unpriced, license or closed, with the evidence | 12,194 free; 4,521 with a fee; 1,062 unpriced; 776 need a license or pass (`license`); 446 closed (December 24, 2026) | A permit or a closed season is noted (`access_note`) only on the camps we have checked: 1,254 on December 24, 2026. A closed camp has cost `closed`; a camp whose note starts "Check first" or "Check before you go" keeps its price, so read the note first. No note does not mean no permit. Name the office. |
| Rules and stay limits | Partly | 5,067 camps (26%) carry a `rules` object | The other camps are unrecorded. Rules are a snapshot, not today's order. |
| Is it open (season) | Partly: a season window on some camps | Counts differ across our pages (about 880 to 1,100). Use the live API. | No window means unrecorded |
| Roads | `road_to_camp` (MCP): the Forest Service (Motor Vehicle Use Map) or BLM record of the road nearest a camp pin, within a mile. Not today's condition. | more than 100 national forests and grasslands, and BLM land in 11 states (December 24, 2026) | No road on record within a mile is "unrecorded": land manager's office, signs and gates |
| Water | `water` field, nearest named stream, toilets | 10,522 camps with a water field; 20,621 toilets | A stream is not drinking water. Gauges are paired for very few camps. |
| Fuel, groceries, dump, propane | OpenStreetMap points, straight-line miles | over 418,000 points | OpenStreetMap is a floor, not a survey. It can be stale. |
| Coffee for the town run | OpenStreetMap cafes and coffee shops, read 2026-11-17 | 22,954, only within 25 straight-line miles of a camp record | Closed, private and unnamed places left out. A floor, not a survey: call ahead. |
| Fire | Wildfire incident reports via the API. Camp fire rules, where a record holds them, are dated snapshots (`trip_check` quotes them). `posted_orders` (MCP) quotes the forest's own alerts page, for five forests: Custer Gallatin, Lolo, Beaverhead-Deerlodge, Idaho Panhandle and Nez Perce-Clearwater. | live | Perimeters are not recorded. An order posted off the alerts page, or after our read, is not here. "Could not read" and "not read" are not none. Name the office. |
| Weather | National Weather Service forecast via the API | live | Forecast only. Outside spring, summer and fall we do not plan. |
| Rig math | Plain arithmetic: water and gas (`rig_math`). `trip_check` (MCP) does a whole trip on given dates: gas and water in the game's rig numbers, the forecast inside about a week, dated camp fire rules, camps near. | tool | Assumptions are stated, not facts. No roads, closures or permits. No winter nights. |
| Fish near a camp | `fish_near_camps` (MCP): waters where the state recorded or stocked a fish, near free camps | Montana 2,942 free camps (within a mile); California 303, Oregon 292, Washington 164, Wyoming 156 and Utah 84 (within 5 miles), December 24, 2026 | No other state. Oregon's map gives no years. Protected fish have no camps and no places. A record is not a promise of fish; the state's own regulations page has the rules. |
| EV charging | Nearest DC fast charger, snapshot 2026-09-16 | per camp | Say "listed open." Check the network. |
| Cell signal | Not recorded | none | Starlink needs sky view and power. We do not record either. |
| Reserved campgrounds, parks | Not covered by design | none | Recreation.gov, the Park Service |
| What changed since | `changes_since` (MCP, live 2026-11-11): Weather Service alerts quoted as issued and a season window that flipped, for up to three camps since a date | up to 3 camps a call | A failed read is not "nothing new". Road and fire-order changes are not watched: call the office |

Known count differences on our own pages (read 2026-11-11, so you can explain them if you see them): the `/ai` page says 9,700 camps have water on record while `GET /api/camps?water=1` returns 10,522; older pages have shown other free-camp counts than the API returns. When counts disagree, quote the live API and say which call you used.
