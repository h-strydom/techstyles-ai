# 19. Does repeating an order keep archers from shooting?

**Seen** (`20261217-030721`, map 2006, 23:47): 14 archers had two woodcutters as their targets. For ten seconds they stood 5 to 7
tiles away, their range is 5, and the woodcutters lost 2 or 3 health a second: one archer's worth. Every second the script gave
whoever wasn't shooting yet the same order again.

**Hypothesis:** the repeated order makes them start over, so they never get in range. Whoever has a soldier or a villager as a
target should be left alone.

**Test:** the drill `archers-attack` (20 archers at a base with 25 villagers), ten tuning maps, 3 minutes, the version before
(`f3997a6`) against the version with the rule.

**Pass mark, set before the matches:** more enemy villagers killed, and the 95% range of the difference above 0. Not more
soldiers lost, beyond luck.

## Result

Batches `20261217-032125` (before) and `20261217-031635` (after), 3 minutes per drill.

| Ten maps | Before | After | Difference, 95% range | Better / worse / same |
|---|---|---|---|---|
| Enemy villagers killed | 5.0 | 4.4 | -2.5 to +1.2 | 3 / 5 / 2 |
| Enemy soldiers killed | 7.1 | 6.7 | -1.2 to +0.3 | 3 / 4 / 3 |
| Own soldiers lost | 2.5 | 1.6 | -4.5 to +1.2 | 2 / 6 / 2 |

**Verdict: didn't hold.** Repeating the order isn't what keeps them from shooting. The rule stays, because it does no harm and gives
fewer orders.

**What the recordings do show** (archers against targets without arrow armour, damage per second of aiming): our archers do about
half of what the built-in AI's do at the same distance, 0.45 to 0.82 against 1.35 at 5 tiles. Most of the time there are five or more on
one target, and then only the front row reaches it. That's [experiment 20](020-focus.md).

**Second look, not planned beforehand:** that drill has hardly any archers to fight. In `archers-v-archers` (12 against 12,
`20261217-033951` before, `20261217-033226` after, [data](data/019-archers.csv)) the rule does help: 4.7 instead of 6.5 own soldiers lost
and 14.3 instead of 13.4 killed, a trade that is 2.7 better (+0.1 to +5.4). Just beyond luck, and found after the fact, so it counts as a
hint rather than proof. Reason enough to keep it.
