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

**Failed: none of the three reaches the pass mark.** Every one has about two more villagers at 16 minutes, not three, and every one has
fewer soldiers. Ten maps each, AI version `c5a990b`, `*` where the 95% range of the difference with "neither" leaves out 0:

| At 16 minutes | Neither | 7 on food | Click 3 later | Both |
|---|---|---|---|---|
| Click | 7:33 | 7:49 * | 8:48 * | 8:46 * |
| Villagers | 30.7 | 32.8 * | 32.9 * | 32.9 * |
| Soldiers | 11.8 | 8.8 * | 10.2 * | 9.1 * |
| Town centre idle after 8:00, seconds | 75 | 19 * | 29 * | 21 * |
| Resources spent | 4345 | 4282 | 4550 * | 4444 |
| Batch | `20261217-050740` | `20261217-053129` | `20261217-055519` | `20261217-061910` |

Every map: [data](data/021-feudal-food.csv).

The built-in AI in the same matches: 33 villagers, 8 to 9 soldiers, 4600 to 4700 spent.

- The town centre really did stand still for lack of food, and both changes fix that.
- Seven on food doesn't earn more, it only moves soldiers into villagers. Clicking later does earn more: 205 resources (55 to 347).
- The two-map look was too kind: there the version with both had more soldiers than neither. Two maps show whether something works
  as meant, not whether it's better.
- Both stay off. Whether the larger economy pays off after 16 minutes is a new question, with its own pass mark:
  [experiment 22](022-later-click.md).
