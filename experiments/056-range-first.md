# 56. The range before the mine, and no gold that waits for wood

**Seen** in four matches (harness `opening.py`): the first archer comes between 10:59 and 12:26, the fourth between 12:44 and 14:12, the second range between 12:46 and 16:05. From 11:00 to 18:00 she has 105 to 223 gold and 42 to 80 wood lying
around on average. She clicks for the Feudal Age around 7:20, a minute and a half before PromiDE, and then can't pay for the range when she arrives.

**Hypothesis:** the wood for a mining camp, right before the first range, costs half a minute. The 100 gold at the start pays for two archers, which take the range more than a minute.

**Change**, in a rush only:

- Nobody mines before the first range is placed.
- In the Feudal Age, with less than 100 wood and 120 gold or more, one miner stays and the others cut wood.

**Pass mark** on maps 2004 to 2013, medians: the first range 20 seconds sooner, the fourth archer no later, less than 100 gold on average from 11:00 to 18:00, and at least as many soldiers made by 18:00.

## Result

Checked on map 2006, `20261217-135830`, won at 32:06: the first range finished at 10:32 instead of 11:31, ordered the second she reached the Feudal Age. The fourth archer came at 14:27 instead of 13:53. The mine was only ordered at 11:10, because a second
lumber camp took the wood at 10:48. Since then the first mine goes before the second lumber camp (that part is in the harness). Ten maps next.

In the ten maps of `20261217-140333` (still without the rule that keeps wood for the mine): range between 10:18 and 11:05, mine between 10:46 and 13:27, fourth archer between 13:53 and 15:27. That's later than before the change, so this part of the pass mark **failed**. The rule that keeps the wood for the first mine plays next.
