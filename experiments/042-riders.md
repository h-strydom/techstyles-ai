# 42. Knights along with the archers

**Seen in the recordings**: from 31:00 on she has food and gold she can't use, and no wood. Map 2013 (`20261217-100557`) at 32:00: 1258 food, 328 wood, 670 gold. Map 2009 (`20261217-100124`) at 34:00:
1451, 26 and 824. She makes skirmishers, up to 40, which need wood. Knights need food and gold, and beat both skirmishers and mangonels.

**Change** (`add-riders 1`): in the Castle Age against skirmishers, a stable and up to twelve knights. They go along four tiles behind the group. Mangonels within 16 tiles are theirs, and with four of
them everyone within 12 tiles who shoots. Not in reach of a town centre or tower.

**Pass mark, set before the matches:** ten maps, killed minus lost up with a 95% range that leaves out 0, and more matches won.

## Result

**From the game data:** a knight kills a mangonel in 5 hits (9 seconds) and an elite skirmisher in 4 (7 seconds). Arrows of elite skirmishers do 1 damage to a knight, so one needs 300 seconds.

The drill is `knights-to-mangonels`: 14 archers and 6 knights against 2 mangonels and 8 skirmishers.

**First look at matches: not enough of them.** Version `890a652` with every rule on, against `07beb8d`, maps 2009 (`20261217-101417`) and 2013 (`20261217-101853`). No win.

| | 2009 before | 2009 now | 2013 before | 2013 now |
|---|---|---|---|---|
| His soldiers killed | 23 | 34 | 68 | 54 |
| Own soldiers lost | 30 | 81 | 86 | 73 |
| Castle Age, after his | 6:14 | 4:23 | 5:45 | 4:12 |
| Knights made | 0 | 7 | 0 | 10 |

- Map 2009, 30:30: 41 soldiers, nearly all skirmishers, met 10 knights and a skirmisher. 38 died in 48 seconds. She had one spearman, and no knight yet. He'd had knights since 26:00 and she went on making skirmishers.
- Map 2013, 33:10: 58 soldiers with 7 knights met 12, two of them mangonels. 47 died in 78 seconds. Three mangonels died in the fights that followed, so the knights do go for them, but too late.
- The tower rule works on map 2009: the group went in. That's also how it met the knights.
