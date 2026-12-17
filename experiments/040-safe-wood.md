# 40. Wood behind us, not in front

**Seen** by the user: "she also cuts wood towards the enemy and then gets perma pushed off, when safe forest are just behind her".

**The recordings agree** (`woods.py` in the harness). Map 2013 (`20261217-095356`): the second lumber camp, at 18 minutes, stood 31 tiles towards the enemy, with his soldiers within 10 tiles
for 389 seconds. The third stood 37 tiles towards him. Two woods of 55 and 56 trees stood 13 tiles from her town centre, 7 and 12 tiles on the far side of it. On map 2009 her camps were 5 to
15 tiles towards him, and nobody came.

**Cause:** she chooses the first camp, the game all others.

**Change** (`safe-wood 1`, `camps.per`): she looks for woods up to 35 tiles away. Each costs its distance from home, and every tile towards the enemy counts twice. The cheapest without a camp of
ours gets the next one. If she finds none, the game chooses.

**Pass mark, set before the matches:** no camp more than 15 tiles towards the enemy while there's a wood of 12 trees closer, and seconds with enemies near a camp at least halved, with a 95%
range that leaves out 0. Two maps first, then ten.

## Result

**First look: it works.** Version `07beb8d`, the same two matches. Every later camp was at most 20 tiles from her town centre, and none stood more than 14 tiles towards him. Enemies stood near a later
camp for 0 seconds on both maps; on map 2013 that was 389. Her villagers worked next to enemies there for 41 seconds instead of 272.
