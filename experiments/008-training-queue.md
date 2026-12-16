# 8. One villager waiting behind the one being trained

**Why:** in a trial match the town centre stood still for 1 or 2 seconds after almost every villager, 18 times, because
the next one is only ordered when the last one is finished.

**Hypothesis:** letting one unit wait in the queue removes those gaps. That's about 25 to 35 seconds before the click, and
the Feudal Age should come that much sooner.

**Change:** `training-queue=1`, nothing else.

**How it's played:** like [experiment 6](006-opening.md): ten tuning maps, our AI in both seats, 20 openings, compared
with both batches of experiment 6, opening by opening.

**Pass mark, set before the matches:**

- the town centre stands still for less time, beyond luck
- the Feudal click isn't later, beyond luck

## Result

Batch `20261216-223947`, version `d20becd`, 20 openings against both batches of experiment 6
([data](data/008-training-queue.csv)).

| Average per opening | Without | With | Difference, 95% range | Better / worse / same |
|---|---|---|---|---|
| Town centre standing still | 79.0 s | 66.4 s | -23.9 to +0.3 s | 18 / 2 / 0 |
| of which pauses between villagers | 38 s | 20 s | | |
| Feudal click | 9:21 | 9:12 | -25.9 to +10.3 s | 15 / 5 / 0 |

**Verdict: can't tell yet, by a hair.** The pauses halved, which is what the queue is for. But two openings lost villagers
to a boar and clicked up after 10:30, and that's enough to blur the average. The queue goes into the new opening, and
[experiment 12](012-nineteen-villagers.md) tests it there by leaving it out.
