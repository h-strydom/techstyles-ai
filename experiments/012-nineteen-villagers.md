# 12. The 19-villager build order

**Why:** the user picked [this build order](../PLAN.md) as the target. It clicks up 50 seconds sooner than the one we had,
with two villagers fewer.

**Hypothesis:** with the town centre busy, the first boar lured on time and food brought in when it runs out, our income is
enough for a click close to the limit of 7:05, even before the scout can push deer.

**Change:** a new opening, all at once:

- two houses at the start, built by all three villagers (the user's standard opener)
- sheep walk to the town centre as soon as they're ours
- the new build order's numbers: who works where, the mill with 11 villagers, the click with 19
- one villager always waits in the queue
- the first boar is lured with 7 villagers (the user's standard opener)
- helpers go to a boar only once it's within 8 tiles of the town centre
- a hurt villager the boar is after goes inside and stays there until it's dead (the user's trick)
- out of food, everyone who carries 8 or more brings it in

**Plan changed on the way.** The idea was to prove each part on the old opening first. The user pointed out that there's
no use in playing an opening we're about to replace. So the whole opening is built first, and then each part is switched
off by itself, to see what it's worth. That answers the questions of experiments 8 to 11 as well.

**How it's played:** like [experiment 6](006-opening.md), against both its batches. After that, the same with one part
switched off at a time.

**Pass mark, set before the batch:**

- the stage 1 table in [PLAN.md](../PLAN.md), all rows but the deer. If it fails, the rows that failed say what's next
- a part stays if switching it off makes the click or the town centre's idle time worse, beyond luck and beyond 13 or 8
  seconds, or loses more villagers or boars, beyond luck. A part that makes no difference is kept only if it makes the
  rules simpler

## Checks before the batch

| Batch | Version | Seen |
|---|---|---|
| `20261216-233437`, 2 matches | `4edce06` | Clicks at 8:03, 8:12, 8:15 and 8:35, no villager lost. Two houses: yes. Sheep home: yes, all killed within 2 tiles. Lure with 7: yes. Helpers came too late, at 3 tiles: the rule skipped everyone working on sheep or wood, because the game calls that hunting too. Hurt villagers came out again with the boar still alive. In every opening the town centre had no food for about a minute around 3:00, because a hunter only walks back with 35. All three were changed. |
| `20261216-233827`, 2 matches | `27a9904` | Clicks at 8:19, 8:41, 8:29 and 7:51, no villager lost. Helpers leave at 8 tiles and arrive before the boar does: good. A hurt villager still comes out early, cause unknown, but goes to the sheep and not to the boar. The town centre works without a break until Loom is done at about 7:10, then waits 40 to 90 s for the 500 food. The second boar came on time only in the opening that clicked at 7:51; in the others at 6:48 or later. So now we order the second lure ourselves, with 12 villagers: one hit, then straight into the town centre. |
| `20261216-234401`, 2 matches | `582402d` | Clicks at 7:50, 8:17, 8:11 and 7:51, one villager lost. With the second boar on time: 7:50 and 7:51. In the other two the order only came after 6 minutes: the AI can't send anyone to a boar it hasn't seen. Our orders to walk home got in the way of the game's own, so those are gone. The scout now circles the town centre at 10 and at 21 tiles before it leaves, for the boars as well as the sheep ([experiment 13](013-find-the-sheep.md)). |
| `20261216-234751`, 2 matches | `4362bd8` | Clicks at 7:23, 7:24, 7:28 and 7:32. All 8 sheep found in every opening, nearly all by 2:40. Both boars killed by 4:51, nobody lost. Everything does what it should, so the batch can start. |
| `20261216-235121`, stopped after 3 of 10 | `4362bd8` | The user saw the lumber camp on the far side of the wood, and villagers walking back and forth. Measured: the camp was 11 to 25 tiles from the town centre and only came at 2:45, and woodcutters were called to every boar. Now we choose the spot ourselves, on our side of the nearest wood, and woodcutters stay where they are. Every AI now also plays from one shared table of openings. |
| `20261216-235620` and `20261216-235846`, stopped | `ac86ef8`, `22096f5` | Clicks at 7:25 to 7:48. The game ignored our spot for the camp, so it became an experiment of its own ([14](014-lumber-camp.md)). Poseidon's villagers marched off with the army, because nothing said which units are soldiers in the Dark Age: fixed. |
| `20261217-000759`, 2 matches | `50297f4` | Clicks at 7:32, 7:39, 7:40 and 7:50. |
| `20261217-001913`, 2 matches | `51e2244` | Clicks at 7:55 to 8:05: worse. Sending people from food to wood at 350 food meant waiting 25 to 33 seconds for the last of the 500. Now at 470. |
| `20261217-010116`, 2 matches | `41b08e0` | Clicks at 7:28, 7:28, 7:29 and 7:40: 7:31 on average. Everyone drops off just before the click ([experiment 16](016-which-opening.md) showed where the time went). |

## Result

Batch `20261217-012546`, [data](data/012-opening.csv), version `f415660`, 20 openings on the ten tuning maps, against
the version of [experiment 16](016-which-opening.md).

| | Average | Worst | Pass mark | |
|---|---|---|---|---|
| Feudal click | 7:42 | 8:29 | 7:30, never after 8:10 | failed by 12 s |
| Town centre stands still | 34 s | 55 s | 15 s | failed |
| Without room | 0.3 s | 3 s | 0 | nearly |
| Boars not brought in | 0 | 0 | 0 | passed |
| Villagers lost | 0.2 | 2 | 0 | failed |
| Idle seconds per villager | 1.2 s | 1.8 s | 5 s | passed |
| Furthest camp from its resource | 0.5 tiles | 1 tile | 2 tiles | passed |
| Unspent at the click | 123 | 170 | 100 | failed |

The last drop-off made the click 10 seconds sooner (-18 to -3), on 16 of 20 openings.

**What's next:** in 9 of 20 openings she then waited 10 to 30 seconds with 480 to 497 food. The rule only called in people who carry 3 or
more, and right after a drop-off nobody does. Below 50 missing, everyone now brings in whatever they have. Switching off one
part at a time waits for that.
