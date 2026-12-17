# 26. Skirmishers last, at home too

**Seen** on map 2007 of `20261217-071734`, from 21:58 to 22:30 (`homefight.py` in the harness): 21 of ours against about 14 raiders near her town centre.
She lost 17 archers and 3 spearmen, they lost 4. Her archers had a target all the time: 252 of 312 archer-seconds it was a skirmisher, who takes 1
damage from an arrow. Theirs aimed at her archers and nobody else. The same on map 2006 (488 skirmisher, 476 archer) and in
`20261217-064541` on map 2006 (324 and 188).

**Two causes, both bugs:**

- At home the archers only got an order when they had no target, and by themselves they take whoever is closest: the skirmishers in front.
- The attackers do have the rule "skirmishers last", but it compared the number of enemies with the number of skirmishers times 180. So it
  never worked when there was a skirmisher.

**Change:** at home archers aim like the front group: closest raiders first, skirmishers only when nobody else is left, seven archers per target, and all
choose again every four seconds. The attackers' rule compares the right numbers, and they choose again as well.

**Guess:** in both drills at least two more enemy soldiers killed for each batch average, and fewer of ours lost.

**Test:** two new drills, ten maps each, before (`607dcc2`) and after:

- `home-defence`: 14 archers at home, 8 archers and 6 skirmishers 14 tiles from her town centre (with `go-odds 100 stay-odds 130`, or she
  starts by leaving)
- `archers-v-mixed`: 14 archers at the enemy's door, 8 archers and 6 skirmishers at home

**Pass mark, set before the matches:** "enemy soldiers killed minus own lost" goes up in both drills, with a 95% range that leaves out 0 in at
least one of them and in neither a range below 0.

## Result

**Failed: no difference.** Ten maps each, `607dcc2` before and `7c4ef1a` after, "enemy soldiers killed minus own lost":

| Drill | Before | After | Change, 95% range | Batches |
|---|---|---|---|---|
| `home-defence` | +1.4 | 0.0 | -1.4 (-7.3 to +4.9) | `20261217-073228`, `20261217-073602` |
| `archers-v-mixed` | +1.5 | +1.1 | -0.4 (-4.9 to +4.2) | `20261217-073938`, `20261217-074314` |

The range is wide, so a small difference either way is still possible. It stays in the AI behind `aim-together`, off.

**Why not?** More of the shots do go to archers, but the archers don't shoot much to begin with (`shots.py` in the harness: only archers with an enemy within 8
tiles count, seconds per match):

| | In range with a target | Walking away from them | Walking towards them |
|---|---|---|---|
| Ours, `archers-v-mixed`, before | 266 of 684 | 163 | 81 without a target, 133 with one |
| Ours, after | 238 of 727 | 218 | 78 and 125 |
| Built-in AI, same drills | 60 of 187, 33 of 109 | 9 and 5 | |

Walking away is the rule that pulls back from a fight we're losing. Archers run as fast as the archers behind them, so they only get shot. That's
[experiment 28](028-no-pulling-back.md).

The fight on map 2007 that started this was one fight. The bugs were real, but the conclusion was too quick.
