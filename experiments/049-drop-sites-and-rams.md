# 49. His drop-off sites in order, and the rams

**Asked for:** "resource priority gold > wood > stone > farms. Each drop site should be checked for villagers, we just fill them with guards in that priority", "we just need to send the rams in", and
"a few weird times where we just stand and get attacked".

**Change** (`army.lua`, `hands.lua`):

- Places are worth gold 24, wood 15, stone 10, berries 4. His mining camps, lumber camps and mills are places too, and more urgent the longer nobody looked.
- Where he works, four stay. Too few of us left for that? Then the guards of something less important come back to the group.
- Guards shoot soldiers before villagers. Two of the four are skirmishers, if there are any.
- Two rams or more go for his town centre, then for the closest building. The army goes along.
- When only one command gets through, whoever has waited longest goes first.
- A second lumber camp from ten woodcutters, not fourteen.

## Result

Without the game, 36 situations (`army_sweep.py`: his and our numbers, with and without the tower, three places where his soldiers gather):

| | we lost | killed | his villagers left |
|---|---|---|---|
| before | 174 | 202 | 627 |
| **this order** | 310 | 498 | 389 |
| same order, smaller differences | 314 | 413 | 478 |

It costs soldiers, nearly all where archers alone meet six or more skirmishers. The simulation trains no skirmishers for us, the game does. Rams: his town centre down 96 seconds after the first two set off.

In the game (`20261217-115522`, map 2013): **lost**, ended at 18:54. 21 of ours lost for 2 of his from 15:25 on; 5 shooters against 11 at 18:00. It never got to the guards or the rams, so neither is tested. Same opening as the
match before, which she won: one match says little either way. What went wrong is experiment 50.

**Pass mark**, still open, on map 2013: rams leave within a minute of the second one, fewer than five guards lost to single skirmishers, and a win before 36:26.
