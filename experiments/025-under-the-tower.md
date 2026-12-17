# 25. Villagers near a tower

**Seen** on map 2007 of batch `20261217-065751` (`near.py` in the harness): from 20:45 to 24:00 four to ten archers stood in the enemy's base, with at
most 5 enemy soldiers alive. At 21:15 there were 14 lumberjacks within 10 tiles of them. In the whole match they killed two villagers.

**Cause:** nobody within 11 tiles of a tower is a target, unless the group has 8 or more. Of the villagers within 14 tiles of the group, and 7 or
more from the town centre, nearly all were closer to the tower than that: most of them within 7 tiles, the others 7 to 11.

**Change, two settings:**

- `over-reach 4`: an archer stands 4 tiles back from what it shoots, so from outside the tower's reach it can hit someone 7 tiles from the tower
- `ignore-tower 5` instead of 8: with at most two soldiers near, a group of 5 doesn't mind one tower. It needs about 12 seconds per archer

**Found on the way, a bug** (map 2006 of `20261217-070650`): from 16:00 to 20:50 seven archers stood still 10 tiles from a tower. The enemy had no
soldiers at all from 14 to 22 minutes, and 3 to 18 villagers behind that tower. Whoever is too close to a tower walks back to the last point
of the trail, but that point was saved just before the tower came into sight, 9.6 tiles from it. Now a point within 14 tiles of the tower
is replaced by the one before, or by home. This is fixed for everyone and not part of the test.

Later on that map 15 archers went past the tower and lost 7 to it. Probably four villagers were inside, and each adds an arrow. So `ignore-tower` now
only counts for a tower with nobody in it.

How often she stood still at a tower before: `frozen.py` in the harness.

**Guess:** villagers killed goes up by at least three per match.

**Test:** two maps first, then ten tuning maps, 30 minutes, with and without.

**Pass mark, set before the matches:** enemy villagers killed goes up, with a 95% range that leaves out 0, and "enemy soldiers killed minus own
lost" doesn't go down by more than 3.

## Result
