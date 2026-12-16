# 4. Looking for villagers where they work

**Why:** when nobody is in sight, Artemis walks in a circle around the enemy's town centre. Archers see about 6 tiles, so
she walks past whole groups of villagers. A human goes to the woodline and the mines. Buildings stay known once seen, so
the AI may know where they are too, without cheating.

**Change:** with nobody in sight she walks to the lumber camps, mining camps and mills she has seen, 14 seconds each, and
around the town centre when the straight way leads under it. The circle remains for when she knows none.

**Pass mark, set before the matches**, against the same version without it on `archers-attack`:

- more enemy villagers killed, beyond luck
- no more own soldiers lost, beyond luck

## Result

Averages over the ten tuning maps at 8 times speed, version `e19a9ab`
([data/004-archers-attack.csv](data/004-archers-attack.csv)).

| `archers-attack` | Without | With camp visits | Difference, 95% range | Maps better / worse / same |
|---|---|---|---|---|
| Enemy villagers killed | 6.7 | 8.7 | -2.0 to +5.9 | 7 / 3 / 0 |
| Own soldiers lost | 1.3 | 1.5 | -0.4 to +0.8 | 3 / 4 / 3 |
| Own soldiers lost under the town centre | 0.4 | 0.6 | 0.0 to +0.5 | 0 / 2 / 8 |

**Verdict: can't tell yet.** It looks better, but ten maps aren't enough to rule out luck: matches range from 2 to 17
villagers killed. It needs about twice the maps.

**Seen on the way** (by the user, watching): a group wedged at the edge of the town centre's reach until it died. Walking
to camps leads past it more often. That's [experiment 7](007-the-way-back.md), so more maps wait for that fix.
