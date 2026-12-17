# 25. Villagers near a tower

**Seen** on map 2007 of batch `20261217-065751` (`near.py` in the harness): from 20:45 to 24:00 four to ten archers stood in the enemy's base, with at
most 5 enemy soldiers alive. At 21:15 there were 14 lumberjacks within 10 tiles of them. In the whole match they killed two villagers.

**Cause:** nobody within 11 tiles of a tower is a target, unless the group has 8 or more. Of the villagers within 14 tiles of the group, and 7 or
more from the town centre, nearly all were closer to the tower than that: most of them within 7 tiles, the others 7 to 11.

**Change, two settings:**

- `over-reach 4`: an archer stands 4 tiles back from what it shoots, so from outside the tower's reach it can hit someone 7 tiles from the tower
- `ignore-tower 5` instead of 8: with at most two soldiers near, a group of 5 doesn't mind one tower. It needs about 12 seconds per archer

**Guess:** villagers killed goes up by at least three per match.

**Test:** two maps first, then ten tuning maps, 30 minutes, with and without.

**Pass mark, set before the matches:** enemy villagers killed goes up, with a 95% range that leaves out 0, and "enemy soldiers killed minus own
lost" doesn't go down by more than 3.

## Result
