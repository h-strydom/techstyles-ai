# 44. Can Lua place buildings better than the script?

**Why:** experiments 14, 30 and 43. The script can ask for a building near a point, and the game then puts it up to 29 tiles aside.

**Change** (`lua-hands 1`, only in our test harness): a Lua program in AoE2Control gives these orders, with the exact tile. The script still decides when and how many, and takes over when Lua stops.

- Two houses in the first second, one tile from where the villagers stand.
- Lumber camps at the edge of the best wood: behind us first, then beside us. It only counts trees our own units have seen.
- The mining camp with one free tile to the gold, so miners fit in between.
- Barracks, ranges and blacksmith in one block that touches, on the enemy's side.

**Pass mark:** every building where a person would put it, on map 2013.

## Result

Match `20261217-105616` (`1e3b986`), watched by a person:

| | Script (`20261217-102508`) | Lua |
|---|---|---|
| Start houses ordered | - | 0:00 and 0:01 |
| First range | 11:17, 23 tiles aside | 11:10, 9 from home |
| Second range | 18:33, 26 away | 12:48, 11 from home |
| Blacksmith | 20:03 | 14:14 |

Barracks and both ranges were called perfect, and they make a wall. Asked for: camps further back, the second camp later (it came before the Feudal Age), a gap at the gold, no third house. All four are in.
Lua had also looked through the fog (the recorder needs the whole map); now it counts only what our units have seen.

In the next match (`20261217-110514`): two houses until 3:30, and 19 villagers at 7:00 against 16.
