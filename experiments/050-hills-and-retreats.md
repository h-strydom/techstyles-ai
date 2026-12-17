# 50. Hills, retreats, and the boar nobody fetched

**Seen** by the user in `20261217-115522`: the second boar came super late and got in the way of the gold miners, too many barracks builders, a fight uphill that could have been downhill, walking right through his army, and turning
round to fight with the reinforcements still far away.

**Why:**

- The boar: in 22 of 23 matches it was at the town centre between 4:18 and 5:13. Here nobody was sent between 3:48 and 10:08, although it stood 18 to 22 tiles away. The script's search found nothing. We don't know why.
- Barracks: we sent two builders, the game added a third.
- Uphill: at 16:18 she stood at height 0, he at height 2. Higher does 25% more damage, lower 25% less.
- Turning round: "stronger now" at 16:10, 16:39 and 17:56 counted only the skirmishers seen in the last ten seconds, and nobody looked at where our own were.
- Through his army: the meeting point lies near his base, and at 17:06 and 18:18 he stood in between.

**Change:** Lua sends someone to the second boar when nobody went after five seconds, and walks them home. One builder for the barracks. In a fight the height counts, and a higher spot close by is taken first; the meeting point
is on a hill if there is one. Retreats go around his group, or home if it stands in between. Turning round needs all of his known soldiers beaten on paper, clearly so while ours are still coming. At home everyone gathers beside
the town centre until they'd win.

**Pass mark** on map 2013: the second boar at the town centre before 5:15, no more than two on the barracks, no retreat through his group, no fight started from lower ground with a higher spot within eight tiles.

## Result

Without the game, 90 situations with the map's real hills (`army_sweep.py`), half of them with his soldiers coming all the way after us:

| | we lost | killed | his villagers left | lost to his town centre or tower |
|---|---|---|---|---|
| before | 595 | 1635 | 911 | 105 |
| hills and retreats | 556 | 1626 | 864 | 93 |
| **and gathering at home** | 560 | 1669 | 804 | 84 |

Small gains. With archers only, as the simulation did first, gathering at home made no difference. 

In the game, `20261217-120843`: **won, by the user's verdict; the file says otherwise.** The match ended at 39:12 without a declared winner, probably because it was quit, and the runner then writes player 2. At that moment we had 129
population and 61 shooters, he had 21 villagers and no soldiers. This doesn't count as an official win.

| Pass mark | |
|---|---|
| Second boar before 5:15 | Failed: the lure only began around 5:18 |
| No more than two on the barracks | Passed: one |
| No retreat through his group, no fight from lower ground | Not measured |

Two rams brought his town centre down at 34:11, the first time in a match. 30 soldiers lost, 14 of them in reach of a town centre or tower; eight in half a minute (experiment 52).
