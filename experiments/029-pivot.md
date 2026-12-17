# 29. Pivot under pressure

**Seen** by the user, watching a match: she's attacked by skirmishers, keeps building archers, is overwhelmed, and has hundreds of food lying around. "It should
almost instantly pivot, drop more ranges and then spam army until it pushes them back, not until that happens can it safely boom to multiple TCs."

**The recordings agree** (`pressed.py` in the harness, batch `20261217-074730`):

- Map 2013 at 22:00: 15 archers and 6 skirmishers against 19 skirmishers, 453 food and 555 gold in the bank, no soldier trained for two minutes. Two
  ranges, against four in the matches that the built-in AI wins most clearly.
- Map 2009 at 24:00: 25 of ours against 26 skirmishers. Four minutes later 4 against 18. 693 to 815 food unused from 30:00 on.
- It's food and gold that pile up. Wood is nearly always under 60, and skirmishers and ranges are paid in wood.

**Three causes, all in our own rules:**

1. At 35 villagers she saves for the Castle Age, whatever stands at the door, and that stops nearly all training.
2. "Skirmishers instead of archers" only holds in the Feudal Age. After that it's 40 archers again.
3. From the Castle Age on she wants three town centres and 40 farms, so the wood is gone.

**Change** (`pivot 1`, `pivot.per`). While their army counts for more than ours, until ours is a third larger:

- if at least half of what they shoot with is skirmishers: no archers, up to 40 skirmishers (also without pressure, in every age)
- a third range from 28 villagers, a fourth from 36
- at least 42% on wood, more when food piles up, and against skirmishers at most 10% on gold
- no saving for the Castle Age, unless there's 900 food and 250 gold left over; no second town centre; at most 24 farms

And always: an enemy skirmisher counts for more the more of our army are archers. It was 1.8 whatever we had ourselves.

**Guess:** more soldiers trained between 16 and 30 minutes, less in the bank, and fewer lost for each one killed.

**Test:** first maps 2009 and 2013, to see whether it behaves. Then ten maps, 35 minutes, with the settings of experiment 27, against its `after` batch.

**Pass mark, set before the matches:** "enemy soldiers killed minus own lost" goes up, with a 95% range that leaves out 0, and no more villagers lost on
average. Also written down: soldiers trained, bank at 24 and 30 minutes, matches won.

## Result

**First look**, version `e478393`, maps 2013 (`20261217-090216`) and 2009 (`20261217-090651`). The pivot itself works:

- Map 2013: skirmishers from 17:04 on, a third range at 20:00. At 20:00 21 soldiers against 13, at 24:00 they had no army left. 0 villagers lost, it was 18.
- Map 2009: 8 skirmishers trained in the two minutes before 22:00, and then 16 against 7.

Neither match was won, and "killed minus lost" hardly moved (-46, it was -49, and -33, it was -25). What went wrong after the won fight:

1. She saved for the Castle Age and trained nobody from 24:00 to 26:00, with over 500 wood. Now skirmishers go on while there's 200 wood.
2. She remembered the most skirmishers ever seen, so against knights she kept making them. Now a lost army is forgotten, and knights are met with spearmen.
3. 700 to 1100 gold lay unused. Now nobody mines from 350 gold on while skirmishers are the answer.
