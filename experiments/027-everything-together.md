# 27. All of it together, in full matches

**Why:** experiments 23 to 25 each fix something seen in a full match, but matches differ a lot, because the built-in AI picks another plan every time.
Two maps say whether a rule does what it should, not whether she gets better. So: one large comparison first, and the parts after that.

**Test:** archer opening (`opening 2`) against the built-in AI on Hardest, 35 minutes, ten tuning maps (2004 to 2013).

- **before:** `c5a990b`, the version of experiment 21, nothing on
- **after:** `607dcc2` (experiment 26 failed, so without it), with `go-odds 100`, `stay-odds 130`, `upgrade-first 1`, `food-share 45`, `over-reach 4`, `ignore-tower 5`

**Pass mark, set before the matches:** "enemy soldiers killed minus own lost" goes up, with a 95% range that leaves out 0, and fewer villagers lost on
average. Also written down: matches won and lost, villagers and soldiers at 22 and 30 minutes, time of the Castle Age.

**If it passes**, everything goes on in all three AIs, and then each part is switched off once: a part that makes no difference, or makes it worse, goes.

## Result
