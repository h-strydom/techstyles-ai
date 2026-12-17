# 39. Farms before the second range

**Seen in the recordings** (`20261217-094923` map 2009, `20261217-095356` map 2013): she's in the Feudal Age 1:24 to 1:43 before him, and then runs out of food.

| | 2009 she | 2009 he | 2013 she | 2013 he |
|---|---|---|---|---|
| Farms at 16:00 | 4 | 13 | 5 | 15 |
| Farms at 18:00 | 5 | 16 | 9 | 16 |
| Food at 20:07 | 3 | 885 | 34 | 673 |
| Villagers at 24:00 | 32 | 40 | 39 | 41 |

**Cause:** farms only got wood that the barracks, two ranges, the blacksmith, houses and archers left over.

**Change** (`farm-first 40`): in the Feudal Age with one range standing, until there's a farm for 40 in 100 villagers: no second range, no blacksmith, no more than four archers, three on gold.
Not while they are in our base or their army is larger.

**Pass mark, set before the matches:** at least ten farms at 16:00, 40 villagers at 24:00, and the Castle Age at most two minutes after his. Two maps first, then ten, where killed minus
lost mustn't get worse.

## Result

**First look: the food is there.** Version `07beb8d`, maps 2009 (`20261217-100124`) and 2013 (`20261217-100557`).

| | 2009 before | 2009 now | 2013 before | 2013 now |
|---|---|---|---|---|
| Farms at 16:00 | 4 | 11 | 5 | 11 |
| Villagers at 24:00 | 32 | 44 | 39 | 46 |
| His villagers at 24:00 | 40 | 41 | 41 | 41 |
| Castle Age, after his | 7:40 | 6:14 | 6:20 | 5:45 |

Two of the three marks are met, the Castle Age is still four minutes too late. From 18:00 to 24:00 she has 200 to 490 food and keeps spending it on soldiers. Neither match was won.
