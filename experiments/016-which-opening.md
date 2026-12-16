# 16. Did the opening get slower?

**Why:** version `4362bd8` clicked at 7:23 to 7:32 in its check. The later ones click at 7:40 to 8:20. Those were two matches each,
and on different maps.

**Hypothesis:** it did get slower. The later version keeps woodcutters away from the boar, so one villager fewer eats it. About
130 food less came in by the click.

**How it's played:** both versions on the ten tuning maps, 9 minutes, the same AI on both sides.

**Pass mark:** if the old one clicks sooner, beyond luck and by more than 13 seconds, we go through the changes in between one by
one until we find it. If not, the new one stays.

## Result

Batches `20261217-003344` (old, `4362bd8`) and `20261217-004614` (new, `5c1d98b`), 20 openings each.

| | Old | New | Difference, 95% range | Better / worse / same |
|---|---|---|---|---|
| Feudal click | 7:41 | 7:53 | +3 to +21 s | 3 / 15 / 1 |
| Worst time without room for a villager | 256 s | 8 s | | |
| Unspent at the click | 130 | 101 | -58 to -10 | 14 / 5 / 0 |
| Food brought in by 8:00 | 1136 | 1095 | | |
| Wood brought in by 8:00 | 321 | 346 | | |

**Verdict: it did get slower, by 12 seconds, beyond luck but just under the 13 we set.** So the new one stays. It moved work from
food to wood: the lumber camp comes sooner, and the first woodcutter with it. One opening of the old version never clicked up:
[the house bug](015-stuck-house.md), gone in the new one.

**Seen on the way:** both lose most between 7:00 and 8:00. Sheep run out, and 14 people bring in 13 food a minute each instead of
20, with about 100 food in their hands while the town centre waits for it. So next: everyone drops off just before the click, and
the 7th villager stays on food, as in the user's standard opener.
