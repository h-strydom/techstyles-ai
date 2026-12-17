# 21. Enough food after the click

**Seen** in full matches against the built-in AI (`20261217-041024`, `20261217-042044`): between 8 and 24 minutes our town centre stands
still for 57 to 247 seconds, theirs for 30 to 85. Nearly always there's no food. We click with 19 villagers, then 12 go to wood, and
only 4 or 5 gather food: 40 to 60 food a minute, while villagers alone cost 120. At 16 minutes we have 27 to 32 villagers and they
have 33 to 36, although we're in the Feudal Age two minutes earlier.

**Two possible causes, tested apart and together:**

- **too few on food**: `food-floor 7`, at least seven gather food from the click on, and the wood gives way
- **clicking too early**: `feudal-more 3`, three more villagers before the click

**Test:** archer opening (`opening 2`) against the built-in AI on Hardest, 18 minutes, ten tuning maps, four ways. First two maps of
each to see that it does what it should.

**Change of plan before the batch:** the first two maps showed that `food-floor` did nothing. Our own order at the click sent 12 people to the
wood whatever the target was, and the game is slow to send any back. Now that order follows the target, and woodcutters get an order to
pick berries when at least two people are missing there.

**Pass mark, set before the matches:** compared to neither, at 16 minutes at least 3 more villagers, and no fewer soldiers. The 95%
range for villagers doesn't include 0.

## Result
