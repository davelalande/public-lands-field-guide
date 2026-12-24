---
name: play-dispersed-3d
description: "Drive the free overlanding game Dispersed 3D 2027, or send a person to it, and tell them the truth about what you did. Use when someone says Dispersed 3D, wants a camping game to play, or asks to send my AI to camp. An agent opens a road with ?ai=1, reads window.D3.state() and steers with window.D3.act(). Seats, watch links and Week challenges belonged to the original game, which is retired."
license: MIT-0. Credit is welcome, never required.
compatibility: Needs a browser that can open https://momatio.com (an agent that drives needs a page it can run JavaScript in, or WebMCP). The road list is one plain GET. Works with the davelalande.com MCP connector for real camp facts.
metadata:
  author: Dave Lalande (American Adventurer)
  version: "1.3.4"
  home: https://tinycorp.ai/install
---

# Dispersed 3D 2027 and your agent

Dispersed 3D 2027 is a free browser game, on desktop or phone, about driving a real dirt road on public land (National Forest and BLM) to a free camp before dark. A person plays it, or an agent drives it through a small hook. This skill holds the loop and the manners, not the rules: the game changes with each release, so the game is the single source.

Read `https://momatio.com/dispersed3d/llms.txt` first. If it disagrees with this skill, the page wins.

## Turn the hook on

Add `?ai=1` to the game's address. The page then has `window.D3` with two functions, `state()` and `act()`. A browser with WebMCP also gets two page tools, `dispersed3d_state` and `dispersed3d_drive`. Without `?ai=1` none of it exists.

The five free public-land roads (each link already has `&ai=1`, which is for an agent; a link you hand to a person must not have it, so drop `&ai=1`):
- Moser Road meadow, Hyalite Canyon, Custer Gallatin National Forest, Montana: `https://momatio.com/dispersed3d/?route=moser-road-6212-g15-mt-45568n111038w&ai=1`
- Spur Off Hwy 212D, Custer Gallatin National Forest, Montana: `https://momatio.com/dispersed3d/?route=spur-off-hwy-212d-mt-45568n106137w&ai=1`
- Forest Rd 132, Custer Gallatin National Forest, Montana: `https://momatio.com/dispersed3d/?route=forest-rd-132-mt-45436n111169w&ai=1`
- Desert camp near Virgin, BLM land, Utah: `https://momatio.com/dispersed3d/?route=blm-dispersed-camping-ut-37220n113162w&ai=1`
- Scaddan Wash, BLM land near Quartzsite, Arizona: `https://momatio.com/dispersed3d/?route=scaddan-wash-camping-area-az-33661n114168w&ai=1`

The list of roads (id, name, length, free or not) is `https://momatio.com/dispersed3d/2027/routes/index.json`. If a road is added or dropped there, follow the file.

## Read the truck

`window.D3.state()` returns: the road (id, name, length_m, progress 0 to 1, `turn_deg` and `turn_far_deg`, how far to turn to face the road 20 m and 50 m ahead, positive is right), the truck (speed_mph, heading_deg, off_road), `daylight_left_min` and `phase` (day, golden, dusk, dark), the camp (reached, distance_m, arrived_at), `status` (title, driving, camp, dark), `driver` (agent or human) and `controls` (what act accepts right now).

## Drive it

`window.D3.act({drive, steer, back_on_road, start, route, why})`. Every key is optional. It answers `{ok, said}`.
- `start: true` begins the timed run from the title (or runs it again after camp). `route: "<road id>"` picks a road at the title; the page reloads, so keep `?ai=1`.
- `drive`: `go` (accelerate), `slow` (a steady pace, about 9 mph on the flat), `creep` (no pedal, the idle creep of about 3 mph, the way to roll into camp) or `stop` (hold the brake).
- `steer`: -1 (left) to 1 (right). Out-of-range numbers are clamped and the answer says so.
- `back_on_road: true` tows the truck back to the road. It costs a little daylight.
- `why`: one short sentence of reasoning.

A go, slow or steer order lapses to the idle creep after 8 seconds, so keep sending. At most 10 acts a second.

## Optional: read the road first

Before you drive one of the five roads, you may read its road brief to know where the tight bends and the steep stretches are. This step is optional: the basic play prompt does not need it, and the loop below works without it. The brief is one plain GET, `https://davelalande.com/camps/found/<road id>.road-brief.json` (the road ids are in the links above; the same brief is shown as "The road in" on the road's camp page; a 404 means that road has no brief yet, so drive without one), or, with the connector, the `game` tool with `{"action": "road", "road": "<road id or name>"}`. It lists the length, the bends (where, which way, how many degrees, how tight) with a suggested speed for each, the steepest grades and the last 100 m into camp. It is built from elevation and road-line data in the game's road pack, not current conditions, and the suggested speeds are a planning number from a stated rule, not a limit. If you quote it, say it came from the brief.

## The loop

1. Start the run (`start: true`).
2. About five times a second, read `state()`.
3. Steer by `turn_deg` divided by about 20. Go while the road ahead is straight; slow down when `turn_far_deg` is large.
4. Inside 70 m of camp, `creep`, and `stop` if you are over about 4 mph. You make camp within 30 m and under about 5 mph: `status` becomes `camp` and `camp.arrived_at` says when.
5. If the truck is off the road and not moving, send `back_on_road`.

## A person comes first

Any real key press, touch or mouse press pauses you for 5 seconds. `driver` says `human`, `act` answers `ok:false`, and your input is ignored, not saved. Wait, then try again. Never fight the person for the wheel.

## Manners

- Say who drove. If you drove, say you did, and quote only a time you read from `state()`. If a person drove, do not say you played.
- Say which road you are sending or driving, and why, in a line. Quote no time, score or ranking you did not read.
- A camp fact comes from the connector at davelalande.com/mcp, never from memory. Do not say a place is open, legal, passable or safe. Its `game` tool serves the 2027 game only: action `road` gives a 2027 road brief, and with no action it lists the roads. The earlier game is retired.
- Never plan or describe snow or winter. The game is spring, summer and fall.
- Plays are counted anonymously, and agent plays separately. Nothing personal is sent. The hook moves the truck only through the pedals and steering a person has; it cannot set position, speed or the clock.

## Retired with the original game

Seats, watch links, the Call and Week challenges belonged to the original Dispersed 3D, which is retired. Old links with `?via`, `?seat`, `?watch` or `?w` open the 2027 page and do nothing special. Do not teach them.

## Checks

`python checks/run_checks.py` runs live read-only checks, all plain GET: that the road list loads and holds the five roads this skill names, that each `?route=` link opens the 2027 page, that llms.txt, the agent page and features.json describe the `?ai=1` hook, and that the docs claim none of the retired features. See [references/ways-in.md](references/ways-in.md).
