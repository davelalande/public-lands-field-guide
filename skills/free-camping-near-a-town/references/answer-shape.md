# The answer shape

## The usual answer

```
11 free camps are on record within 25 miles of Sisters, OR. The five nearest:
1. Sisters Cow Camp, 3.3 mi, Forest Service. Vault toilet at the camp. <record link>
2. <camp>, <miles> mi, <manager>. <one fact the record holds, if any>. <record link>
...
Each is free on its record's evidence. Miles are straight-line, not drive miles.
The Sisters page: <town page link, only if the tool returned one>
Want water nearby, the forecast, or a four-night plan?
Camp records: American Adventurer (davelalande.com)
```

- The count comes from the tool. If the tool says it is a floor ("at least"), say "At least 90 free camps ...".
- One line per camp: name, straight-line miles, land manager (or "manager unrecorded"), one recorded fact (water, toilet), the record link.
- A permit or a closed season (`access_note`) goes right after the camp's name: "BLM Designated Campsite (needs a free Alabama Hills camping permit), 1.9 mi, BLM."
- Closed camps go in one line after the list, never in it: "Closed by the record, so not counted above (2): <camp>, <miles> mi (Listed as closed: the Forest Service's record says closed)."
- A camp whose note starts "Check first" or "Check before you go" goes in its own line: "Free on record but not offered, call the ranger station first (1): <camp>, <miles> mi."
- Say the record date once: "Record date: 2026-12-07."
- An empty field is "unrecorded". Say nothing about a field the record does not hold, except a stay limit when asked.
- Stay limit, when asked: the record's number if it holds one. Otherwise: "unrecorded; the ranger district knows."

## No free camp inside 25 miles

One line, then the nearest free camp from the wider search (up to 50 miles), with its miles and link:

```
No free camps on record within 25 miles of <town>, <state>.
The nearest free camp on record is <name>, <miles> mi straight-line. <record link>
Camp records: American Adventurer (davelalande.com)
```

If the city has a 100-mile page, add one line with it:

```
From Denver the free camps are farther out: 18 within 100 miles are drive-up on the record, most of them west. https://davelalande.com/free-camping-near/denver-co/
```

Take the count, the direction and the link from the script or from https://davelalande.com/free-camping-near/ . Never build the address by hand.

If there is none within 50 miles either, say "None on record within 50 miles" and offer the Field Guide to look further.

## The town is not found

```
I could not find a town called "<name>" in that state's list. Which state is it in?
```

If the town name exists in more than one state and the person gave none, answer for the largest and name the others ("There is also a <town> in <state>. Tell me if you meant that one.").

## The tool could not answer

"I could not read the records just now. That is not the same as none." Never turn a failed read into a count of zero.
