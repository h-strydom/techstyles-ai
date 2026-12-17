# 58. No long walks home

**Seen** in `20261217-140333`, map 2005 (lost) and map 2004 (won):

- Map 2005, 26:40 to 28:50: eighteen of ours stood still in a clearing with a narrow way out. The way is searched on tiles of two by two, and on that grid the clearing is closed. Meanwhile four others were killed alone near his town.
- Map 2005, 22:20 to 24:09: twelve of ours against ten skirmishers, estimate 0.8 to 1. She walked home, 60 tiles, with the ten behind her, lost some seventeen and killed next to nobody. Skirmishers are as fast as we are.
- Map 2004, 30:03: eleven walked off a lone mangonel, because the farmers next to it counted as its escort. A minute later two mangonels killed more than twenty.

**Change:**

- Where the grid has no way out, the game looks for it.
- With archers or skirmishers close behind us, home more than 22 tiles away and the estimate at 0.6 or better, she turns round and fights. With them that close she only breaks off below 0.7 instead of 0.9.
- Villagers aren't a mangonel's escort.
- A post that some of ours just had to leave gets no new guards for two minutes: on map 2007 two at a time went to the same farms twelve times.
- Guards also shoot villagers who stand in his town centre's reach, from outside it.

**Pass mark** on maps 2004 to 2013: seven wins of ten, and no group standing still for a minute.

## Result

Without the game, 154 situations: 1910 lost and 2425 killed, against 2124 and 2468. In the game:

Checked on map 2005, `20261217-145731`: **won at 38:30**, lost in the three batches before. 23 of ours died, none in his fire, against 257 the last time. The first mine stood at 11:04 and the fourth archer at 13:47, against 12:10 and 14:36 (experiment 56). Ten maps next.

Ten maps, `20261217-150236`, stopped after five: **failed.** Two wins (2006 at 42:25, 2008 at 46:05), one loss (2004 at 52:00) and two matches without a winner after 60 minutes. The version before won four of the same five, and faster.

| Until 23:00, average of the five maps | Version before (`140333`) | This one |
|---|---|---|
| Soldiers made | 29.0 | 32.2 |
| Soldiers lost | 7.2 | 18.0 |
| His soldiers killed | 13.6 | 16.8 |

The economy got a little better, the fights worse. On map 2004, 21:46, seven of ours turned round on ten skirmishers while four others stood ten tiles further on. First the seven lost, then the four. The simulation preferred this rule, but nobody waits further on in it: for this
question it's no use.

**Changed:** breaking off is at 0.9 again. She only turns round at 0.85 or better, and with fewer than three of ours within 30 tiles outside the group. Everything else of this experiment stays. The simulation calls this worse (2144 lost against 1910), so the ten maps decide.
