# 67. Hitting back: which stance for whom?

**Question:** the user, watching: "way to many units are on don't attack stance, it cripples any slight chance we have of the in game retaliation doing something useful".

**Found:** AoE2Control's manual has "stand ground" and "no attack" the wrong way round. [Experiment 46](046-stay-on-his-gold.md) fixed that for the archers, but the raiding code, written later, used the manual's name.
So every scout, knight and militia has been told not to attack, since experiment 61. They only fought when ordered to, once an update.

**Before:** seconds with one of his soldiers within 2 tiles (shooters: 5), and the share of them without a target. All on map 2013.

| Match | Unit | Seconds | Without a target |
|---|---|---|---|
| 20261217-212531 | Knights | 442 | 43% |
| 20261217-211945 | Knights | 482 | 34% |
| 20261217-212531 | Militia | 108 | 38% |
| 20261217-223642 | Militia | 11 | 100% |
| 20261217-224454 | Scouts | 78 | 42% |
| 20261217-223642 | Archers | 1590 | 36% |

Whoever walks away has no target either, so zero isn't the goal.

**Corrected after the first match with the fix:** that table mixes two things. Split into who stands still and who walks, for units away from home (27 tiles), the share without a target:

| Match | Unit | Stands | Walks |
|---|---|---|---|
| 20261217-212531 | Knights | 17% of 70 s | 57% of 245 s |
| 20261217-212531 | Archers | 2% of 734 s | 81% of 135 s |
| 20261217-223145 | Archers | 6% of 345 s | 75% of 427 s |
| 20261217-225255, with the fix | Archers | 27% of 115 s | 95% of 221 s |
| 20261217-225255, with the fix | Skirmishers | 24% of 246 s | 91% of 328 s |
| 20261217-225255, with the fix | Shotels | 35% of 84 s | 54% of 245 s |

So the stance is the smaller part of it. Most of the time they walk past him because **we order them to**: a unit with a move order doesn't hit back, whatever its stance. At home the standing skirmishers went from 17% and 21% to 14%,
the archers from 16% and 24% to 7%. Away from home it didn't get better. No riders were in this match.

**Changed:** nobody is told not to attack any more. Hand to hand fighters are on defensive: they go for who comes close, and return. Shooters too within 25 tiles of home, and on stand ground further out, where they
would otherwise run after villagers under his town centre. The scout is on stand ground.

**Pass:** for standing knights below 10%, and no more soldiers lost to his town centre than before.

**What this means for the older experiments:** the results of the raiding openings (1, 3, 4, 6, 7, 8) were all played with this fault. They have to be played again before one of them is dropped for good, the drushes included.

**Next question:** which of our orders make them walk past him: regrouping, following, or going home?
