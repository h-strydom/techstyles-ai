# 22. Does a later click pay off later?

**Why:** in [experiment 21](021-feudal-food.md) three more villagers before the click gave 2 more villagers and 205 more resources spent at
16 minutes, but 1.6 fewer soldiers. An economy pays back over time, and the matches stopped at 18 minutes.

**Guess:** by 26 minutes the later click has trained at least as many soldiers, and still has more villagers.

**Test:** archer opening (`opening 2`) against the built-in AI on Hardest, 30 minutes, ten tuning maps (2004 to 2013), AI version `c5a990b`,
`feudal-more 0` against `feudal-more 3`. Only this one of the three ways goes on, because it's the only one that earned more.

**Pass mark, set before the matches:** at 26 minutes more villagers with a 95% range that leaves out 0, and on average no fewer soldiers
trained. Also written down, but not part of the mark: matches won and lost, soldiers killed minus lost, time of the Castle Age.

**If it fails**, `feudal-more` stays 0 and we look for the extra income elsewhere.

## Result
