# 28. Archers who don't pull back

**Seen** in experiment 26: our archers spend 163 to 218 of about 700 archer-seconds near the enemy walking away from them, the built-in AI's 5 to 9 of 109 to 187.
A group pulls back when the enemy is 1.4 times as strong (`stand-ground 140`). From archers and skirmishers nobody gets away.

**Guess:** staying until the end kills more than it costs.

**Test:** `stand-ground 140` against `9999` (never), in two drills, ten maps each: `archers-v-mixed` (14 archers against 8 and 6 skirmishers) and
`archers-v-archers` (12 against 12). Same AI version.

**Pass mark, set before the matches:** "enemy soldiers killed minus own lost", both drills together, goes up with a 95% range that leaves out 0.

## Result
