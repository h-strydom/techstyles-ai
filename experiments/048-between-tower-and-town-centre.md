# 48. Stuck between a tower and a town centre

**Seen:** "we get stuck between a tower and TC and then stutter walk to death and then throw the lead". Match `20261217-113501`, the third version of experiment 46, stopped at 21:53. At 17:00 she had 13 archers and
skirmishers against 2, and had killed 9 for 6. At the end: 33 soldiers lost for 14, and **21 of the 33 under his town centre or tower**.

**Why:**

- Six or more ignored towers. The gap between the town centre (30, 85) and the tower (46, 83) counted as free ground, and the way to his gold led through it.
- In reach of the town centre she stepped out, into the tower's reach, and then turned back to the same gold. From 17:56 to 20:30 they died there one at a time.
- One to three soldiers went on alone, "stronger now" and "too strong" in turn.

**Change** (`army.lua`): towers always count. A group keeps two tiles more distance than one soldier. Under fire it goes to the closest spot clear of everything, all the way, and leaves that place alone for two and a
half minutes. A place is only worth going to if there's a clear spot within nine tiles of it. Fewer than four go home when his soldiers are near.

**Pass mark:** on map 2013, no more than a tenth of our losses under a town centre or tower, and no lead lost there.

## Result

Without the game, five scenes, deaths under his town centre and tower: 69 before, 1 after. In the game: not played yet.
