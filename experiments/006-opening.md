# 6. A clean opening

**Why:** every AI needs a good start, whatever it does next, and the drills can't show it: they begin in the Feudal Age.

**The plan to follow** is the standard archer opening, "22 population" (21 villagers and the scout). Steps from
[AoE Companion](https://aoecompanion.com/build-guides/archer-rush):

| Villagers | Where |
|---|---|
| first 6 | two houses, then sheep |
| 7 to 10 | lumber camp, wood |
| 11 to 17 | first boar at 11, a mill and 4 on berries from 12, second boar at 15, the rest on sheep and boar |
| 18 to 21 | second lumber camp, wood |
| then | Loom, Feudal Age |
| on the way up | 2 more on wood, 3 on gold, the barracks at about 60% |
| Feudal Age | two archery ranges, villagers 22 to 25 on gold, then farms |

The scout opening is the same with 20 villagers, 4 more on wood and no gold on the way up, and one stable.

**How fast can it go?** The game's own rules give the limit: 18 villagers at 25 seconds each, plus 25 for Loom, is a
click at 7:55, and 130 seconds later it's Feudal Age at 10:05. Anything later is a town centre that stood still.

**Hypothesis:** the plan is right, but the rules that carry it out have never been tested, so it falls short of the
limit. We expect the town centre to stand still for more than 15 seconds, mostly for lack of food, because food only
comes in as fast as sheep and boars are brought home.

**How it's played:** the ten tuning maps, 12 game minutes each, 8 times speed. Artemis plays both seats, so every match
gives two openings, 20 in all. Both are Byzantines, because they have no bonus in the Dark Age; Mayans start with an extra
villager. The same batch is played twice, to see how much results move by themselves.

**Known before the batch:** three trial matches on map 2004, as Mayans, clicked up at 8:59, 9:04 and 9:52, and the last
one lost 3 villagers. Its first boar was already killed at 1:32. The user had seen that too: the first boar is taken too
early.

**Pass mark, set before the matches:** the table for stage 1 in [PLAN.md](../PLAN.md). This is the starting point that
later changes are measured against, so we don't expect it to pass.

**The target changed while this was playing.** The user picked a faster build order, with 19 villagers instead of 21. The
matches here use the 21-villager one, so they're scored against the marks above as they stood at the start: a click at
8:20 on average and never after 9:00. They remain the baseline for experiments 8 to 11, which compare like with like.

## Result

Batches `20261216-220700` and `20261216-222315`, both at version `3d5664f`, 20 openings each
([first](data/006-first.csv), [again](data/006-again.csv)).

| Average per opening | First | Again | Pass mark | |
|---|---|---|---|---|
| Feudal click | 9:15 | 9:27 | 8:20 | failed |
| Latest Feudal click | 9:52 | 10:21 | 9:00 | failed |
| Town centre standing still | 75.9 s | 82.0 s | 15 s | failed |
| No room for a villager | 4.3 s | 4.1 s | 0 s | failed |
| Boars not brought in | 0.3 | 0.4 | 0 | failed |
| Villagers lost | 0.2 | 0.5 | 0 | failed |
| Idle seconds per villager | 1.1 | 1.2 | 5 | passed |
| Furthest camp from its resource | 0.7 tiles | 0.6 tiles | 2 tiles | passed |
| Most unspent of one resource at the click | 134 | 137 | 100 | failed |

**Verdict: the hypothesis held.** The town centre stands still for 76 to 82 seconds. Waiting for food is the largest part
in the first batch, about 39 seconds, and 30 of those fall between 1:30 and 3:00: the starting food is spent, and the
first boar hunt has taken villagers off the sheep. Another 33 seconds are short pauses, 1 or 2 seconds after nearly every
villager.

**How much results move by themselves.** The two batches are the same in everything, and still the click differed by 12
seconds on average, with a 95% range of +0.1 to +25.7. Our own test would have called that a real change. So from here on:

- A change is compared with both batches together.
- Besides being beyond luck, it has to be bigger than what identical batches differ by: 13 seconds for the click and 8
  seconds for the town centre standing still.

This was decided before any result of experiments 8, 9 and 11 was seen.
