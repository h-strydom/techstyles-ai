# 9. When to lure the first boar

**Why:** the user noticed that we lure the first boar too early. The recording agrees: on map 2004 it was killed at 1:32,
with about 6 villagers at work, and 2 villagers died doing it. In the
[build order we follow](../PLAN.md) villager 10 lures it; in the
user's standard opener it's villager 7, walking straight from the town centre.

**Hypothesis:** with few villagers the boar lives long enough to kill someone. Waiting until there are more means it dies
faster and nobody is lost. Sheep feed the town centre until then, so waiting costs nothing.

**Change:** the first boar waits for a number of villagers. Two versions: `first-boar=7` and `first-boar=10`.
The game still picks which villager goes; sending the new one from the town centre would be a later step.

**How it's played:** like [experiment 6](006-opening.md), each version against both its batches.

**Pass mark, set before the matches.** A version passes when:

- the town centre stands still for less time, beyond luck, or the Feudal click is earlier, beyond luck
- no more villagers are lost and no more boars left alive than before, beyond luck

If both pass, the one with the earlier click stays. If they're closer than experiment 6's two batches are to each other,
10 stays, because that's what the build order does.

**Changed after the baseline, before these matches:** the first pass mark used to be "fewer villagers lost, beyond luck".
The baseline lost only 4 villagers in 20 openings, so 20 more can't show a drop, even to zero.

## Result

**First try, void.** Batches `20261216-225602` (villager 7) and `20261216-231225` (villager 10), version `d20becd`. The
switch didn't work: in both, the first lure still went out with 4 or 5 villagers in most openings, as without it. So they
tested nothing, and their numbers aren't a verdict on the question. We found out by checking when each lure began, which
from now on happens in one match before a batch is played.

The switch now turns hunting off altogether until there are enough villagers. Both versions are played again, with the
same pass mark.
