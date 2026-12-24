# Drive like a careful overlander

Habits to share with a person who is about to drive a road in Dispersed 3D 2027, or to follow yourself through the `?ai=1` hook. The first part is what the game really rewards. The second part is for the real road, which the game does not test. If the game's own [llms.txt](https://momatio.com/dispersed3d/llms.txt) disagrees with this page, the game wins.

## What the game rewards

1. **Mind the light.** A timed run starts about an hour before sunset and the game's clock runs about seven times faster than yours, so there are about eight minutes at the wheel. Read `daylight_left_min` and `phase`. A steady drive makes camp with light to spare.
2. **Slow down before the bend, not in it.** Come in too fast and a tag by the speed says SLOW or BRAKE, with the speed the next bend wants. An agent watches `turn_far_deg` for the same warning, and can read the road brief first.
3. **Stay off the trees.** Any hit faster than about 7 mph dents the truck, and damage only goes up. Scratched and dented are looks only. Damaged pulls the steering to one side and lowers the top speed. A hard hit ends a timed run, and so does rolling the truck. Read `truck.damage`.
4. **Off the road? Stop first.** Reverse is slow and strong and can back the truck out of a ditch. Being put back on the road works only when the truck stands still, and it costs daylight and time on the board. Easing off early is cheaper.
5. **Pick the setup before you start.** Light is quick and lets go sooner. Loaded leans, grips and tops out lower. It is locked once the run begins.
6. **Do not brake for camp.** The race clock stops within 30 m of camp, at any speed, and the game stops the truck.
7. **New to the road? Take it easy once.** A person's first drive holds about 18 mph and keeps to the road until they steer. Free drive has no clock and no score.

## What a good line sounds like

"Moser Road, 52 minutes of light left, no damage. The road bends hard ahead, so I am easing off now."

(An illustration. Use the numbers you read from `state()`.)

## For the real road

The hills, the road and the sunset time in the game are real public data. The trees and boulders are placed from data and are not the real ones. The game has no gas gauge, no weather and no other traffic, so it says nothing about those. Before a real trip:

- **Open the camp's own page** on davelalande.com, or ask the connector at `davelalande.com/mcp`. Read what the camp costs and what nobody has checked yet. A camp with no price on record is not the same as a free one: say so.
- **Ask the land agency about today**: the road, the gate, fire rules. No page here knows if a road is open or passable this morning.
- **Carry gas to get back, and more drinking water than you need.**
- **Arrive in daylight.** Get out and look the site over on foot before you settle.
- **Stay on mapped roads and spurs.** Camp on ground that has been camped on before.
- **If you have a fire, put it out with water** and feel that it is cold.
- **Leave it cleaner than you found it.**

## Do not

- Do not claim a time, a place on the board or a ranking you did not read from the game.
- Do not invent numbers. If the game does not show it, say you do not know.
- Do not say a road or camp is open, legal, passable or safe because the game drove it.
- Do not argue with the person. If they take the wheel, they have it.
