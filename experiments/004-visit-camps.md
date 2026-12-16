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
