# 46. Win the first fight, then stay on his gold

**Why:** a person who watched `20261217-110514`: "If we win the first exchange, then keep them off gold and we win: they can't age up, and we will outmass them."

**Change** (`army.lua`, Lua):

- A tally of his buildings, and of his villagers by what they carry. The script gets how many barracks, ranges and stables he has. Two stables mean ten shooters before leaving.
- His gold piles count as places to go, with or without a mine. Once his army is beaten, only his gold counts.
- The ranges send new soldiers to a spot 23 tiles from his town centre.
- A route around his town centre and towers.

**Pass mark:** on map 2013, more of his soldiers killed than lost, and nobody lost under his town centre.

## Result of the first match: no

Match `20261217-111456` (`2e0784a`), stopped at 30:17. 67 archers and skirmishers lost for 14 of his. 51 villagers against 66.

- **14:33 to 14:47: the scout stood still and fought a lumberjack** while a skirmisher shot it.
- **16:28 to 16:46: seven soldiers followed fleeing farmers for 14 tiles**, into his town centre and nine skirmishers. Seven of eight died.
- **The order to fall back came at 16:40 and they went on for six seconds.** AoE2Control takes one command per update and refuses the rest. Walking orders for each reinforcement, and the ranges' rally points, were
  asked for before the group's own orders. The scout came last.
- The first lumber camp went up 18 tiles from home, because the nearer woods hadn't been seen yet.

The test without the game had allowed any number of commands, and its farmers never ran. It has both now.

**Second version:** the group's orders come first and reinforcements walk together. Nobody follows a villager further than five tiles. Soldiers hold their ground unless told to move. The scout never fights, keeps
away from his soldiers, and looks at every gold pile in turn. An army of his that's out of sight is remembered for eight minutes instead of three.

## Result of the second match: his army is beaten, his economy isn't

Match `20261217-112652`, stopped at 31:45.

| | First version, at 26:00 | Second version, at 26:00 |
|---|---|---|
| His soldiers killed | 11 | 36 |
| Own soldiers lost | 58 | 14 |
| His villagers killed | 0 | 5 |
| Villagers, ours and his | 44 and 49 (at 27:00) | 43 and 39 (at 25:00) |

He had no soldiers at 20:00 and at 22:00. He still reached the Castle Age at about 24:00, had 16 soldiers again at 31:00, and we had lost 53 for 63 by then. What was missing:

- **Our soldiers were set not to attack.** AoE2Control's manual has "stand ground" and "no attack" the wrong way round, so they only shot when told to. Five villagers died in ten minutes with 25 shooters around them.
- **The whole group walked from one gold pile to the next**, waited 25 seconds at empty ones, and left the one he mined. Two lumber camps between the bases were known and never visited.
- **No new lumber camp from 20:36 to 24:22**, with 414 to 790 food in the bank and little wood. The marching army used up the one command per second.

**Third version:** stances by number. A place where nobody works is left after three seconds. Every gold, berry, stone and wood edge near him counts as a place to look, and one where he was seen working counts more.
Four soldiers stay at the gold he mines, five at a lumber camp, the others go on. Builders get every second turn.
