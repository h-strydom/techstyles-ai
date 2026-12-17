# 54. Which fights, and against whom

**Seen** in `20261217-123412` (experiments 51 to 53), lost; the user called it at about 33 minutes:

- 13:57: seven lumberjacks (40 hit points each) came at four archers. The army code counted them as six soldiers, "too strong", and left for home. There was no soldier of his. One archer lost, and the momentum.
- "We're trading 4 archers for 2 skirms on the drop sites."
- 24:51 to 25:24: six archers and a skirmisher arrived at the meeting point in twos and threes and died to two knights. The rest shot skirmishers while knights killed them.
- 29:31 on: mangonels hit the standing group for 15 to 30 each, again and again.
- From 20:00 on she trained almost only archers, about 60, while about 25 of his skirmishers came. "Trading our archers into their skirms will never favour us."

**The matchups** (harness `matchups.py`, small fights with the game's own hit points, attacks, armour, reload and accuracy). Ours needed against six of his to lose no more than he does, in resources:

| | archer | skirmisher | crossbow | elite skirmisher | knight |
|---|---|---|---|---|---|
| archer | 8 | 18 | 10 | 22 | more than 22 |
| skirmisher | 3 | 8 | 5 | 8 | more than 22 |
| crossbow | 5 | 10 | 8 | 22 | 22 |
| elite skirmisher | 3 | 6 | 3 | 8 | more than 22 |

The estimate the army decides with said 1.2 to 1 for four archers against two skirmishers. At that estimate we lose nearly everyone. The trade is even at about 2.

Against one mangonel, 14 crossbows that stand and shoot lose 849 for 129. Walking up to it, inside its minimum range, they lose 118 for 295. Stepping aside when it shoots is worse than standing.

**Change:**

- Villagers count in a fight only next to soldiers. Against villagers alone: shoot, step back when they're close, shoot again.
- The estimate knows accuracy, spearmen's bonus and mangonels, and 1 now means an even trade.
- Hand-to-hand fighters within three tiles of us get shot first.
- Mangonels: up to them with seven for each and an escort we can beat, otherwise out of their reach.
- As long as he has skirmishers we keep 1.3 of ours for each, knights or not, "beaten" or not.

**Pass mark** on map 2013: no retreat without a soldier of his near, more of his resources lost than ours from 12:00 to 25:00, and skirmishers trained while he has four or more.

## Result

Without the game, 154 situations, 64 of them new, with knights and mangonels:

| | lost | killed | his villagers left |
|---|---|---|---|
| Before | 2643 | 2067 | 2407 |
| Trades and targets | 2420 | 2159 | 2304 |
| and mangonels | 2388 | 2192 | 2292 |

In the game, `20261217-125709`: **won, he resigned at 34:50**, the second official win on this map and a minute and a half faster than the first. At 30:00 we had 26 shooters and he had no soldiers.

Still open: villagers in the open are aimed at for only 3% of the time, the second range comes only between 16:00 and 18:00 while 200 to 330 gold lies around, and guards still leave their posts often. Next: ten maps.
