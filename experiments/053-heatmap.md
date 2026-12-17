# 53. Where the army stands: a heatmap

**Seen** in `20261217-120843`, by the user: the army saw his miners at a camp on gold and left them alone. Measured with the harness's `chances.py`, from the moment we had eight shooters in his half and he had fewer than half as many soldiers:
his villagers spent 17441 seconds in the open, and for 2% of those one of ours was aiming at them. In the match won before (`20261217-114226`) it was 3%. Nearly three quarters of those left alone were lumberjacks.

**The user's rules:** gold > wood > stone > food. A drop-off site > nothing, villagers > nothing. A wood with a drop-off site gets guards before an empty gold. Villagers seen outside his defences: go there at once. Token forces at the other
places. Keeping him off gold is worth almost as much as killing villagers.

**Change:**

- Every place gets heat: gold 20, wood 9, stone 6, food 3; a drop-off site 15 more, villagers 10 more and 2 for each.
- Two or more villagers in the open within 35 tiles, seen by any of ours: the group goes there now.
- Once he has few soldiers left, lookouts go first to his gold (four), then to wood (three) and the rest (two). They stay as long as the camp stands.
- When his town centre falls, the army stops following the rams, splits into fours and searches the map. In this match he built a new one in the far corner, and the match went on for more than six minutes.

**Pass mark** on map 2013: aimed at in at least 10% of the villager seconds in the open, and no more than three minutes between his town centre falling and the end, or the next town centre being found.

## Result

Without the game, 90 situations, now also counting how long his villagers work:

| | Lost | Killed | Died under his fire | His minutes at gold | Elsewhere |
|---|---|---|---|---|---|
| Before | 521 | 1654 | 76 | 3151 | 8845 |
| Heatmap, gold 12 | 493 | 1529 | 54 | 3438 | 7034 |
| Heatmap, gold 20 (kept), with the search | 515 | 1565 | 72 | 3145 | 7108 |

He works a fifth less away from gold, but just as long at gold, and we kill 5% fewer. In the game, `20261217-123412`: failed. Aimed at for 2% of the villager seconds in the open, and lost. She was hardly ever far enough ahead: four archers went home at
14:14, and from 25:00 knights and mangonels decided it (experiment 54).
