# 24. Upgrades before the next villager

**Seen** in batch `20261217-064541` (`gather.py` in the harness): food, wood and gold brought in per villager per minute.

| Minutes | 10-12 | 12-14 | 14-16 | 16-18 | 18-20 | 20-22 | 22-24 |
|---|---|---|---|---|---|---|---|
| Artemis | 13.9 | 14.4 | 14.4 | 15.6 | 15.1 | 15.6 | 14.3 |
| Built-in AI | 15.6 | 15.1 | 15.0 | 15.5 | 17.4 | 18.0 | 18.9 |

Up to 18 minutes it's close, then we fall a fifth behind, with the same number of villagers. By 20 minutes they've spent 900 more.

**Probable cause:** our upgrades waited for food to be left over (150 for the first axe, 225 for the wheelbarrow), and villagers eat every 50.
In the Castle Age the crossbow never came on map 2006, with food and gold for it in the bank: the ranges were probably always training.
We don't record upgrades, so from now on she says when each one starts.

**Change:** `upgrade-first 1`. Axe, horse collar, fletching and wheelbarrow come before the next villager: none is trained while food for one
of them is missing. In the Castle Age the ranges stop training until crossbow or elite skirmisher has started.

**Guess:** from 18 minutes on we gather as much per villager as they do.

**Test:** maps 2006 and 2007 first, to see when the upgrades come. Then ten tuning maps, 24 minutes, with and without.

**Pass mark, set before the matches:** at 22 minutes she has spent more in total than without, with a 95% range that leaves out 0, and has no
fewer villagers and soldiers trained together.

## Result
