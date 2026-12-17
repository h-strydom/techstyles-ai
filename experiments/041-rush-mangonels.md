# 41. One mangonel, one tower

**Seen in the recordings** of `07beb8d` (`fight.py` in the harness).

**Map 2013** (`20261217-100557`): at 30:50 she had 41 soldiers against 5, the battle was won. Then a mangonel came, with one to four skirmishers. 85 seconds later she had 13 left. At most four of
hers were ever within range of it, although up to 26 aimed at it. The user had warned: "mangonel micro is going to be key".

**Map 2009** (`20261217-100124`): 39 soldiers walked up and down near one watch tower from 30:30 to 35:00. At 34:54 33 had an enemy in range, and nobody aimed. Since experiment 33 she never goes near a tower,
and every second everyone close to it gets an order to leave.

**Change:**

- `rush-stones 1` (`stones.per`): a mangonel within 16 tiles, and not more than one enemy for every two of us: everybody walks to within five tiles and shoots it
- `pass-tower 20`: twenty or more ignore a tower with at most two people inside

**Pass mark, set before the matches:** in the drill (14 archers against 2 mangonels and 4 skirmishers, ten maps) archers lost for each enemy killed at least halved, with a 95% range that leaves
out 0. In matches: no minute with 20 soldiers near an enemy and nobody aiming.

## Result

**First look at the drill: no difference.** Version `890a652`, maps 2004 and 2005: 14.5 archers lost without it (`20261217-101247`) and 14.0 with it (`20261217-101332`), 1.5 and 1.0 enemies killed.

**Why:** read from the game data, before upgrades:

| | Damage to a mangonel (50 health) | Hits | Seconds for one attacker |
|---|---|---|---|
| Archer, crossbowman | 1 | 50 | 100 |
| Skirmisher, elite skirmisher | 1 | 50 | 150 |
| Spearman | 3 | 17 | 51 |
| Scout | 3 | 17 | 34 |
| Knight | 10 | 5 | 9 |

Fourteen archers can't do it in time. Thirty with one mangonel might: that's the `crowd-v-mangonel` drill, and it's the case from map 2013. Otherwise it's knights (experiment 42).
