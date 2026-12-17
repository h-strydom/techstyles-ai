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
