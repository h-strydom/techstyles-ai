# Experiments

## The question

Can a scripted AI, tuned by a language model against recorded AI-vs-AI matches, beat the AIs that exist today, at
fighting and not only at economy? And does what it learns hold on maps and opponents it was never tuned on?

## How a test works

- **Matches are recorded.** Every second of game time: each unit's place, health and target. The numbers come from that
  recording, not from watching.
- **Drills** start a match in the middle of something, so one behaviour can be tested in 4 minutes:

  | Drill | Player 1, the AI being tested | Player 2 | Asks |
  |---|---|---|---|
  | `archers-attack` | 20 archers, 22 tiles from the enemy's town centre | 4 skirmishers | does it use a big lead? |
  | `scout-raid` | 3 spearmen and 4 archers at home | 5 scouts, 14 tiles away | does it protect its villagers? |

  Both sides start in the Feudal Age with 25 villagers on an Arabia map. Player 1 is Mayans, player 2 is Franks, and
  player 2 is always played by the game's built-in AI on Hardest.
- **Ten maps, the same ten for every AI.** Results are compared map by map.
- **Is it luck?** We take the difference on each map and resample the maps 10,000 times. That gives a range that holds
  the true average 95% of the time. If the range includes 0, the answer is "can't tell yet".
- **Two sets of maps.** Seeds 2004 to 2013 are for tuning. Seeds 3000 to 3009 are for checking, and nobody looks at
  them while tuning.
- **Written down first.** Each experiment states its question and its pass mark before the matches are played.
  Failures stay in.

## The record of one experiment

Each has its own page, written in two parts. The first is committed before the matches are played, so the history shows
it wasn't written afterwards:

1. **Why**: what was seen that raised the question.
2. **Hypothesis**: what we think is going on, and what we expect to see if that's right.
3. **Change**: one thing, with its commit. Everything else stays the same.
4. **Pass mark**: the numbers that decide it, and the maps they're measured on.

Then, after the matches:

5. **Result**: the batch names, the version that played, the numbers with their range, and every map's numbers in `data`.
6. **Verdict**: held, didn't hold, or can't tell yet. A failed hypothesis stays in, with what it taught us.
7. **Departures**: anything done differently from the plan, and why.

Rules that keep it honest:

- **The same version twice first.** Two identical batches show how much results move by themselves. A change smaller than
  that isn't a finding. For the opening that's 13 seconds on the Feudal click ([experiment 6](006-opening.md)).
- **Many numbers, some luck.** With a 95% range, about 1 in 20 rows looks like a real change by accident. Only the rows
  named in the pass mark decide; the others are leads for the next experiment.
- **Check that the change happens.** New behaviour is played in one or two matches first. Only when the recording shows
  it does what we expect does the batch start.
  [Experiment 9](009-first-boar.md) lost two batches to a switch that did nothing.
- **No extra maps until it passes.** How many maps we play is fixed beforehand. More maps means a new experiment.
- **Checked on unseen maps.** What passes on the tuning maps is played once on the held-out maps before we call it done.

## Arms race

Defending against a bad raider proves little, so our AIs are each other's sparring partners. Poseidon raids with scouts,
Artemis defends; when one gets better, the other has to catch up.

- **One side changes at a time.** The other is frozen, so a better result has one cause.
- **Old versions stay in.** A new defender plays every earlier raider, and the other way round, not only the latest.
  Otherwise the two can go in circles, each forgetting how to beat last month's trick.
- **A new version is kept** when it beats the latest opponent beyond luck, and isn't beyond-luck worse against any
  older one.
- **Outsiders judge.** Naga and the built-in AI are never tuned against in these rounds. They show whether the two are
  getting better at the game or only at each other.
- **Each side has its own score.** Raider: villagers killed, time they couldn't work, scouts lost. Defender: the same,
  turned around.

## What these tests can't say

- Drills are played at 8 times normal speed. An AI may react later in game time than at normal speed, so anything we keep
  gets checked at 2 times as well.
- The built-in AI is a weak raider: it spreads its hits over many villagers. Surviving it proves little.
- Both drills always put the tested AI in the same seat with the same civilization.

## List

| # | Question | Answer |
|---|---|---|
| [1](001-first-version.md) | Does Artemis use a big lead better than Naga, and defend as well? | Attack far better; defence failed on a boar hunt |
| [2](002-keep-out-zone.md) | Does a smaller keep-out zone, only around a town centre she has seen, kill more? | No: ten more archers lost per match |
| [3](003-dive.md) | Should a big group go in under an empty town centre? | No: nine more archers lost per match, on all ten maps |
| [4](004-visit-camps.md) | Should she look for villagers at their camps? | Can't tell yet: looks better, needs more maps |
| [5](005-arms-race-round-1.md) | Is Poseidon a better raider than the built-in AI? | planned |
| [6](006-opening.md) | Is the opening as clean as the standard build order? | No: it clicks up 55 to 67 seconds late; waiting for food, and pauses between villagers |
| [7](007-the-way-back.md) | Does going back the way they came save wedged groups? | planned |
| [8](008-training-queue.md) | Does a villager waiting in the queue keep the town centre busy? | Pauses halved, total gain not proven; asked again in 12 |
| [9](009-first-boar.md) | When should the first boar be lured? | Void: the switch did nothing; asked again in 12 |
| [10](010-hide-from-the-boar.md) | Does going inside save the villager a boar is after? | on hold: needs a drill |
| [11](011-helpers-wait.md) | Should helpers stay at work until the boar has arrived? | Stopped; asked again in 12 |
| [12](012-nineteen-villagers.md) | How close do we get to a 19-villager build order? | Click at 7:42 on average, 12 seconds short of the goal. Parts still to be switched off one by one |
| [13](013-find-the-sheep.md) | Does scouting around home first find all the sheep? | Just short: 7.45 sheep by 7:00, was 5.5 to 6.7; never fewer than 6 |
| [14](014-lumber-camp.md) | Can we keep the lumber camp on our side of the wood? | Yes, by choosing the spot ourselves |
| [15](015-stuck-house.md) | Why did an AI stop at 14 villagers, and does clearing the order fix it? | A house order got stuck. Yes: at most 8 seconds without room in 20 openings |
| [16](016-which-opening.md) | Did the opening get slower since it passed its check? | Yes, by 12 seconds: more wood, less food. It stays, and we know where the time goes |
| [17](017-kiting.md) | Do archers do better when they step back to reload? | No: half the kills against scouts, no difference against foot soldiers. Off, to be tried again at 2 times speed |
| [18](018-split-and-group.md) | When should an army split up for kills, and when group up for a fight? | planned |
| [19](019-same-order.md) | Does repeating an order keep archers from shooting? | No. But our archers do half the damage of the built-in AI's |
| [20](020-focus.md) | All on one target, or everyone the closest? | One target per seven archers. Attack-move loses more soldiers |
| [21](021-feudal-food.md) | Enough food after the click | Failed: 2 more villagers, not 3, and 2 to 3 fewer soldiers. Off |
| [22](022-later-click.md) | Does a later click pay off by 26 minutes? | Being played |
| [23](023-count-their-army.md) | Should she only leave home with at least as many as they have? | Works as meant on two maps, but then she never leaves. Waits for 24 |
| [24](024-upgrades-first.md) | Do upgrades before the next villager pay off? | Being checked |
| [25](025-under-the-tower.md) | Should archers shoot villagers near a tower? | Built, waiting for matches |
| [26](026-skirmishers-last.md) | Do archers win more when they leave skirmishers for last? | No difference. Off. They hardly shoot: see 28 |
| [27](027-everything-together.md) | Do 23 to 25 together win more full matches? | Being played |
| [28](028-no-pulling-back.md) | Should archers ever pull back from archers? | Planned |
| [29](029-pivot.md) | Attacked by a larger army: should everything go into the right soldiers until it's pushed back? | Built, waiting for matches |
| [30](030-near-ranges.md) | Ranges in reach of the town centre? | Built, waiting for matches |
| [31](031-work-on.md) | Villagers chased off: work elsewhere instead of hiding? | Built, waiting for matches |
| [32](032-high-ground.md) | Does she know when she's fighting uphill? | Built, waiting for matches |
| [33](033-finish.md) | His army is gone: how does she end it? | Being checked |
| [34](034-deny-gold.md) | Does standing on his gold stop the knights and archers? | Built, waiting for matches |
| [35](035-mangonels.md) | Can archers step aside from a mangonel's shot? | First drill: she sees the shot, but stepping aside didn't help |
| [36](036-escort.md) | Spearmen as bodyguards for the archers? | First drill on two maps: all knights die, but most archers too |
| [37](037-easy-kills.md) | Villagers in the open: shoot them in passing? | Built, waiting for matches |
| [38](038-catch-up.md) | He is an age ahead: stay home and catch up? | Two maps: staying home helps, catching up needs food (39) |
| [39](039-farms-first.md) | Farms before the second range? | Two maps: more villagers than he has, the Castle Age still too late |
| [40](040-safe-wood.md) | Lumber camps behind us? | Two maps: nobody near them any more |
| [41](041-rush-mangonels.md) | One mangonel or one tower in the way | Being checked |
| [42](042-riders.md) | Knights along with the archers? | Being checked |
| [43](043-a-real-rush.md) | A rush that rushes: ten notes from a watched match | In, played with 44 |
| [44](044-lua-buildings.md) | Can Lua place buildings better than the script? | Yes: nine to eleven tiles from home instead of 23 to 29 aside |
| [45](045-lua-army.md) | Can Lua lead the army? | Better: his army gone by 22:45, but too many lost and nothing done with it |
| [46](046-stay-on-his-gold.md) | Win the first fight, then stay on his gold | His army: 36 killed for 14 lost by 26:00. His economy survived. Third version being played |
| [47](047-scouting.md) | Where should the scout ride? | Built and tested without the game; played once: 75% of our side at 3:00, the scout survived |
| [48](048-between-tower-and-town-centre.md) | Stuck between a tower and a town centre | Reproduced and solved without the game: 69 deaths to 1. In the game: first match won, 36:26 |
| [49](049-drop-sites-and-rams.md) | His drop-off sites in order, and the rams | 498 kills against 202 without the game, at more losses. Lost its one match before guards or rams came into it |
| [50](050-hills-and-retreats.md) | Hills, retreats, and the boar nobody fetched | Won by the user's verdict, not officially; the second boar still late |
| [51](051-six-on-the-berries.md) | Six on the berries after the click | Not played yet |
| [52](052-chasing-and-animals.md) | Chasing into his town centre, and wild animals | One of 28 lost under his fire instead of 12 of 23 |
| [53](053-heatmap.md) | Where the army stands: a heatmap | Lost; villagers in the open still left alone |
| [54](054-trades.md) | Which fights, and against whom | Won at 34:50, the fastest official win so far; ten maps next |
| [55](055-fire-and-riders.md) | Standing in fire, and walking away from riders | Hardly anyone lost under his fire any more, but one win of five |
| [56](056-range-first.md) | The range before the mine, and no gold that waits for wood | Range sooner, but the fourth archer later: the mine waits for wood; next version plays next |
| [57](057-from-outside.md) | Shooting into his town from outside it | **Seven wins of ten** against PromiDE, on the maps she was tuned on |
| [58](058-no-long-walks-home.md) | No long walks home | **Failed**: two wins of five. Turning round too early lost twice as many soldiers; the stricter rule: one of three. Taken out again |
| [59](059-houses-are-the-wall.md) | Houses and production are the wall | On recordings: 32 palisades left to close at 18:00 instead of 52. Plays next |
| [60](060-an-army-to-lean-on.md) | An army to lean on when the opening does not win: one unit paid in gold, two that cost none | Written, plays after 59 |
| [61](061-riders-raid.md) | Scout rush: riders that raid | With the archer rush's army behind it: won 2013 and 2015, 2014 undecided and lost. The raid itself doesn't pay yet |
| [62](062-men-at-arms.md) | Men-at-arms into archers | Won 3 of 3 (2013, 2014, 2015), at 27:53 to 33:47 |
| [63](063-fast-castle.md) | Fast castle: into a boom, and into knights | Three booms lost. Knights: one undecided, one won at 42:54 |
| [64](064-drush.md) | Drush: into archers, and into a fast castle | Into archers won both matches, at 33:06 and 34:42, thanks to the archers and not the drush. Into a fast castle lost twice: knights into camels, which led to the threat matrix, and no gold |
| [65](065-scouts-into-archers.md) | Scouts into archers or skirmishers | Both matches lost: skirmishers into knights, and then not one knight where they'd have won |
| [66](066-unique-unit.md) | Fast castle into a unique unit | Won both matches on 2013, at 42:42 without a castle (nobody mined stone) and at 37:00 with 32 shotels |
| [67](067-hitting-back.md) | Which stance for whom | Riders and militia were told not to attack, since experiment 61. Fixed. But most soldiers without a target walk past him on our own orders |
| [68](068-zeus-extreme.md) | Zeus with the unit control of Extreme | Running |
