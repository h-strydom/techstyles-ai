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
