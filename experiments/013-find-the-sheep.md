# 13. Finding all the sheep

**Why:** the user saw sheep being killed away from the town centre. Measuring that, we found something bigger: by 7:00 an
opening had only 6.7 sheep on average in one baseline batch and 5.5 in the other, and as few as 2. Players count on 8. Every
missing sheep is 100 food, and waiting for food is the largest part of the time the town centre stands still.

**Hypothesis:** the scout wanders too far, too early. Walking a circle around our own town centre first, and only then
leaving, finds the remaining sheep.

**Change:** on both check maps every player had four sheep 7 to 12 tiles from the town centre and two pairs at 21 to 24. The
scout was 80 to 110 tiles away by 4:00. Now it walks one circle at 10 tiles and one at 21, and only then goes to the enemy
(`sheep-first 1`). It's part of the opening of [experiment 12](012-nineteen-villagers.md), and is switched off there by itself.

**Pass mark, set before any match**, on the ten tuning maps, 20 openings, against both batches of
[experiment 6](006-opening.md):

- more sheep found by 7:00, beyond luck, and at least 7.5 on average
- the Feudal click isn't later, beyond luck

## Result

Batch `20261217-012546` (version `f415660`), 20 openings on the ten tuning maps.

| Sheep by 7:00 | Average | Fewest |
|---|---|---|
| Baseline 1, `20261216-220700` | 6.65 | 4 |
| Baseline 2, `20261216-222315` | 5.45 | 2 |
| Now | **7.45** | **6** |

Change: +0.8 (0.0 to 1.6) and +2.0 (1.1 to 2.9). The Feudal click came 10 seconds earlier than in the version before it, not later.

**Verdict: just short of the mark.** The average is 7.45 where 7.5 was asked, and against baseline 1 the range touches 0. Still, no
opening has fewer than 6 sheep any more, so it stays. **Not shown:** that the circles alone did this. Other parts of the opening
changed as well, and the batch with `sheep-first=0` still has to be played.
