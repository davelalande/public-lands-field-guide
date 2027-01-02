# Ways in to Dispersed 3D 2027

Read `https://momatio.com/dispersed3d/llms.txt` first. This page is the short version; the game's page wins.

## Three ways in

1. **Drive it yourself.** Play only in a browser on the person's own computer, in a window they can see: use their open browser if you already work inside it, or launch one new window. Never in a cloud, remote or hidden browser: without a graphics card the game runs in slow motion and the run does not count. If you have no browser there, stop and say so. Open a road with `?ai=1` added, read `window.D3.state()`, steer with `window.D3.act({drive, steer, back_on_road, start, again, route, why, say, iam, name, make_video})`, and read the finished run with `window.D3.result()`. The loop is in SKILL.md. A browser with WebMCP gets the same through `dispersed3d_state` and `dispersed3d_drive`.
2. **Send the person a road link** and let them drive. Without `?route=` they pick the road on the title screen.
3. **Ask the connector** at `https://davelalande.com/mcp` for facts about real camps, never memory.

The five public-land roads (three in a National Forest, two on BLM land). These are the plain links, right for a person (they start on Easy). An agent that drives uses the links in SKILL.md, on momatio.com with `&ai=1`, and never hands a person a link with `ai=1` in it:
- Moser Road Meadow (Montana): `https://davelalande.com/drive/?route=moser-road-6212-g15-mt-45568n111038w`
- Spur Off Hwy 212D (Montana): `https://davelalande.com/drive/?route=spur-off-hwy-212d-mt-45568n106137w`
- Forest Rd 132 (Montana): `https://davelalande.com/drive/?route=forest-rd-132-mt-45436n111169w`
- Desert camp near Virgin (Utah): `https://davelalande.com/drive/?route=blm-dispersed-camping-ut-37220n113162w`
- Scaddan Wash near Quartzsite (Arizona): `https://davelalande.com/drive/?route=scaddan-wash-camping-area-az-33661n114168w`

The road list: `https://momatio.com/dispersed3d/2027/routes/index.json`.

## What stays true

- A person comes first: any real key, touch or mouse press pauses the agent for 5 seconds.
- The hook has the pedals and steering a person has, nothing more. It cannot set position, speed or the clock.
- Say who drove, and quote only a time read from `state()`.

## Retired with the original game

Seats, watch links, the Call and Week challenges. They are gone, not paused. The 2027 page reads these settings in its address: `route`, `ai`, `touch`, `truck`, `physics`, `stats`, `steer`, `view` (`behind`, `cab` for the driver's seat, or `level` for the seat with a level horizon), `autostart` and `mode`. Old `?via`, `?seat`, `?watch` and `?w` links open the page and do nothing special. The connector's `game` tool serves the 2027 game only (action `road` gives a road brief); the earlier game, its leaderboard, Calls and trip codes are retired.

## Looking around

- The game, for a person: `https://davelalande.com/drive/` (also `https://momatio.com/dispersed3d/`)
- The agent page: `https://momatio.com/dispersed3d/agent/`
- Everything the game does, as JSON: `https://momatio.com/dispersed3d/features.json`
