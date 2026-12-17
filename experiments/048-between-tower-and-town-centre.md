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

Without the game, five scenes, deaths under his town centre and tower: 69 before, 1 after. 

In the game (`20261217-114226`, map 2013 against PromiDE): **won, he resigned at 36:26.** The first full match she officially won. 23 archers and skirmishers lost, 2 of them in reach of his town centre or tower: 9%,
just inside the pass mark. Shooters against his at 19:00: 24 to 0, at 26:00: 35 to 3. He reached the Castle Age, with money for one knight. One match, one map: proof that it can be done, not how often.

What still went wrong:

- Single skirmishers killed our guards one by one, while the guards shot at miners. Four at 19:33-19:38 alone.
- For half a minute (24:25-24:52) archers near (40, 63) were hit without an order. CONTROL took one command per update, and the same groups always asked first.
- Four rams stood at home from 32:00 to the end. The script moves them behind a group only the script itself can form, and since experiment 46 Lua leads the army.
- One lumber camp until 22:32.
