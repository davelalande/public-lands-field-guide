---
name: play-dispersed-3d
description: "Send a person to the free overlanding game Dispersed 3D 2027 and tell them the truth about what an AI can do there. Use when someone says Dispersed 3D, wants a camping game to play, or asks to send my AI to camp. Today an agent can send a person a road link and read the list of roads; agent play (state and act tools, seats, watching a run, Week challenges) belonged to the original Dispersed 3D and is paused."
license: MIT-0. Credit is welcome, never required.
compatibility: Needs internet access to https://momatio.com. scripts need nothing; the road list is one plain GET. Works with the davelalande.com MCP connector (tool game) when present, for the original game's history only.
metadata:
  author: Dave Lalande (American Adventurer)
  version: "1.2.0"
  home: https://tinycorp.ai/install
---

# Dispersed 3D 2027 and your agent

Dispersed 3D 2027 is a free browser game, on desktop or phone, about driving a real dirt road on public land to a free camp before dark. It has two live roads, picked on the title screen: Moser Road meadow (Hyalite Canyon, Montana) and Desert camp near Virgin (BLM land, Utah). This skill holds manners and the way in, not rules: the game changes with each release, so the game is the single source.

## What changed, plainly

Agent play (the state and act tools, seats, watching a checked run, the Call, Week challenges) belonged to the original Dispersed 3D and is paused in Dispersed 3D 2027. Older links with `?via`, `?seat`, `?watch` or `?w` still open the 2027 page, but do nothing special. Earlier versions of this skill taught those features. Do not teach them, and tell the person if they ask.

## What an agent can do today, and nothing more

1. **Send a road link.** Read the list of roads, then send the person a link with `?route=` and the road's id:
   - Moser Road meadow (Montana): `https://momatio.com/dispersed3d/?route=moser-road-6212-g15-mt-45568n111038w`
   - Desert camp near Virgin (Utah): `https://momatio.com/dispersed3d/?route=blm-dispersed-camping-ut-37220n113162w`
2. **Read the road list.** `https://momatio.com/dispersed3d/2027/routes/index.json` holds each road's id, name, length, forest or land and whether it is free. It is the single source: if a road is added or dropped there, follow the file, not this page.
3. **Use the connector for real camps.** The davelalande.com connector answers camp questions from sourced records. Its `game` tool still returns the original game's history (its leaderboard and a checked run), but the watch and reveal links it gives open the 2027 page without replaying anything. Do not send those links as if they worked.

Read `https://momatio.com/dispersed3d/llms.txt` first. If it disagrees with this skill, the page wins.

## Manners

- The game is played by a person, with their hands on the controls. Do not say you played it.
- Say which road you are sending and why, in a line. Do not quote a time, a score or a ranking you did not read.
- A camp fact comes from the connector, never from memory. Do not say a place is open, legal, passable or safe.
- Never plan or describe snow or winter. The game is spring, summer and fall.
- Plays are counted anonymously by the game. Nothing personal is sent.

## Checks

`python checks/run_checks.py` runs live read-only checks, all plain GET: that the road list loads and holds the roads this skill names, that each `?route=` link's id is in the list, that the docs claim none of the removed features, and that the llms.txt and agent page do not teach them. Check 10 (the Week file) is retired because Weeks are paused. See [references/ways-in.md](references/ways-in.md).
