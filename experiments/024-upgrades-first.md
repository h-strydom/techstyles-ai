# 24. Upgrades before the next villager

**Seen** in batch `20261217-064541` (`gather.py` in the harness): food, wood and gold brought in per villager per minute.

| Minutes | 10-12 | 12-14 | 14-16 | 16-18 | 18-20 | 20-22 | 22-24 |
|---|---|---|---|---|---|---|---|
| Artemis | 13.9 | 14.4 | 14.4 | 15.6 | 15.1 | 15.6 | 14.3 |
| Built-in AI | 15.6 | 15.1 | 15.0 | 15.5 | 17.4 | 18.0 | 18.9 |

Up to 18 minutes it's close. Then we gather 13 to 24% less per villager. By 20 minutes they've spent 900 more.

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

**First look, two maps** (`20261217-065751`, AI version `c28b5a0`, with `go-odds 100 stay-odds 130`, against `20261217-064541` without upgrades
first). The axe starts at 9:44 and 9:42, horse collar at 12:59 and 12:03, fletching at 15:09 and 16:03, wheelbarrow at 18:19 and 19:42.

| | Without | Upgrades first | Enemy, same matches |
|---|---|---|---|
| Per villager per minute, from 20, 22 and 24 minutes | 15.6, 14.3, 18.1 | 18.0, 16.8, 19.4 | 17.2, 16.5, 16.3 |
| Soldiers at 22 minutes | 10.5 | 24.5 | 17 |
| Villagers at 22 minutes | 45 | 35 | 43 |
| Town centre idle by 22 minutes, seconds | 75 | 251 | 32 |
| Spent by 22 minutes | 7414 | 7034 | 8003 |
| Villagers lost in the whole match (30 minutes; without: 35) | 13 and 64 | 0 and 0 | 0 and 2 |

Better income per villager and for the first time the larger army, but ten villagers fewer, and less spent: the town centre stands still while she
saves for fletching and the wheelbarrow.

**Change before the batch:** the wheelbarrow holds back villagers only from 100 food on, and with `food-share 45` at least 45% gather food from 26 to
36 villagers.
