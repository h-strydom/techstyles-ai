# 30. Ranges in reach of the town centre

**Seen** by the user: "2 archery ranges out there means she has no production if the enemy is on her side", and her archers "get out way too late because of the
walking back into her base and then back out because of the far away placement".

**The recordings agree** (`ranges.py` and `walking.py` in the harness, batch `20261217-074730`, ten maps). We asked for 14 tiles towards the enemy. The ranges
stood mostly 22 to 42 tiles from the town centre, up to 29 to the side. The built-in AI's, on the four maps looked at: mostly 8 to 14. On map 2005 her ranges had
more enemies than friends within 12 tiles for 601 seconds, all ranges together.

**Why so far:** while a building waits to be placed, the game looks further and further away. That's a bug of ours, not a choice.

**Change** (`army-near 8`): at most 8 tiles from the town centre, still on the enemy's side, and an order that isn't placed within three seconds is taken back and
given again. If there was no room, one tile further out in the same direction.

**The direction counts too** (the user, after the first version): 13 of 31 ranges stood more than 45° off the line to the enemy, and in the old version one was behind
her town centre. So the spot is now straight at the enemy with 3 tiles of room, instead of 6.

**Pass mark, set before the matches:** every range within 16 tiles and within 45° of the line to the enemy; seconds cut off at least halved; "killed minus lost" not worse beyond luck. Ten maps, 35 minutes,
everything else the same.

## Result

**First look: half.** Versions `392d782`, maps 2013 and 2009 (`20261217-091221`, `20261217-091653`). Tiles towards the enemy and to the side: 17/15, 3/23 and 14/2 on map 2013;
29/2, 20/19 and 9/4 on map 2009. The third range is right, the first two aren't. Taking the order back every three seconds is too slow, so now it's every time round.
