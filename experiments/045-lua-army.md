# 45. Can Lua lead the army?

**Why:** in `20261217-105616` five archers stood next to his base for 35 seconds and aimed at nobody. Then six skirmishers came. "Pull back" and "stay with the group" took turns every second, and all five died without a
kill. An archer does 1 damage to a skirmisher, so that fight couldn't be won, and should have been left at once.

**Change** (`lua-army 1`): Lua leads the scout and every soldier.

- One decision for the whole group: both sides' damage per second times their hit points, from the game's data. Below 0.9 it leaves, and it doesn't change its mind on the way.
- Four shooters go when they'd beat what we've seen of him. Whoever is trained later follows.
- The scout rides around his town centre again and again.
- The script: a range of his seen means four archers and then skirmishers. No range means only archers.

**Pass mark:** on map 2013, more of his soldiers killed than lost before his Castle Age.

## Result: an army of none, and still no win

Match `20261217-110514` (`9e53881`), ended by hand at 24:40 with 15 soldiers against none and 43 villagers against 40.

| | Script, `20261217-105616` | Lua |
|---|---|---|
| His soldiers killed until 15:30 | 0 | 0 |
| ... until 24:00 | - | 23 |
| Own lost | 5 | 31 |
| His villagers killed | 0 | 2 |

Not passed: fewer killed than lost. But he had no soldiers left from 22:45 on, and nothing was done with that:

- **Seven died under his town centre** (20:58 to 21:16), chasing his skirmishers.
- **A tower at (40, 72) closed the way.** Its reach and the town centre's touched, and the group paced at the edge for minutes.
- **Up to seven of his villagers mined gold** 13 tiles from his town centre, and she didn't know: the scout was dead before that mine was built.
- **Skirmishers do 2 damage to a villager.** Thirteen of them are no threat to an economy.

Next: experiment 46.
