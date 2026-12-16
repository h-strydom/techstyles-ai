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
