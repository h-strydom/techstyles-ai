# 47. Where should the scout ride?

**Seen:** "our scouting pattern also needs work". Match `20261217-112652`, share of the ground within 28 tiles of a town centre that a side had seen:

| | 3:00 | 4:00 | 7:00 | 10:00 |
|---|---|---|---|---|
| Our side, ours | 66% | 68% | 69% | 69% |
| His side, his scout | 71% | 85% | 97% | 97% |
| His side, ours | 0% | 10% | 44% | 64% |

Two fixed circles at home, then three around him, over the same ground again and again. A gold pile and the stone on our side were never seen.

**Change** (`army.lua`): from the first second, the scout rides to where it sees most new ground for the way. Ground within 18 tiles of a town centre counts double. At home until 3:00, then his side, outside his town
centre's reach. When little is left, it goes back to what matters there, longest unseen first: gold and places where he works twice as often, and a ring around his town centre for new buildings.

**Pass mark:** on map 2013, 75% of our side by 3:00 and 75% of his by 8:00, sheep and boars found no later than before, and the scout alive at 15:00.

## Result

Without the game (`scout_test.py`, on the recorded map): our side 74% at 3:00, his side 67% at 7:00 and 84% at 8:00. On map 2006: 65%, 66% and 76%. Leaving home at 3:20 or 3:45 gives 82 to 88% at home, and costs a
minute at his.

In the game: match `20261217-114226`. 75% of our side at 3:00 (pass). Of his side 61% at 7:00 and 87% at 10:00; at 8:00 67%, under the pass mark of 75%. The scout was alive and unhurt at 15:00 (pass). All three gold piles on our side by 2:07, his main gold at 6:06.
