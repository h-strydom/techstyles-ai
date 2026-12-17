# Plan

One thing at a time, each part tested and proven before the next is built on it. Nothing is taken over from other AIs;
they're at most an opponent to fill the other seat.

## Stage 1: reach the Feudal Age perfectly

The target is a build order that players use,
[1 Range Archer](https://www.buildorderguide.com/builds/n82S5EBP0X4bNt4flILo) by rumdiidumdii, with 19 villagers:

| Villagers | Where | Food / wood / gold after it |
|---|---|---|
| 1 to 6 | two houses at once: the first two villagers build one, the third builds the other; then all on sheep | 6 / 0 / 0 |
| 7 to 9 | lumber camp, wood | 6 / 3 / 0 |
| 10 | lures the first boar | 7 / 3 / 0 |
| 11 | a house, the mill, berries; the scout pushes 3 deer home | 8 / 3 / 0 |
| 12 | lures the second boar | 9 / 3 / 0 |
| 13 to 17 | sheep | 14 / 3 / 0 |
| 18 and 19 | wood | 14 / 5 / 0 |
| then | Loom, Feudal Age | |
| on the way up | the barracks and a house (1 builder), 7 from sheep to wood with a second lumber camp, 2 to gold | 4 / 12 / 2 |
| Feudal Age | Double-Bit Axe, one range, archers without a break, a blacksmith, Fletching; then farms and gold | 12 / 12 / 10 |
| 35 | Castle Age | |

**The limit:** 16 villagers at 25 seconds each and 25 seconds for Loom make a click at 7:05, and 130 seconds later it's
the Feudal Age at 9:15. The site's own [uptime calculator](https://www.buildorderguide.com/uptime) uses the same sum.

**Who lures, and when:** this build order uses villager 10. The user's standard opener sends villager 7 straight from the
town centre. [Experiment 9](experiments/009-first-boar.md) compares the two.

The opening is the same for every AI; what they build in the Feudal Age differs. Each skill has its own check, over many maps, and stays in the test suite after it passes.

| Skill | Check | Pass mark |
|---|---|---|
| Never stop training villagers | seconds the town centre stands still before the click | under 15 |
| Click up on time | game time of the Feudal click with 19 villagers (the limit is 7:05) | 7:30 or sooner on average, never after 8:10 |
| Luring | both boars brought in, villagers lost | both, none lost |
| Sheep | found and brought home before the first ones run out | no gap in food |
| Deer | pushed home by the scout | 3 |
| The right job | food / wood / gold at the click, against the table above | no more than 1 off |
| Houses | seconds without room for the next villager | 0 |
| Building placement | tiles from each camp to what it's for; farms at the town centre or mill | 1 or 2 tiles; no camp without its resource |
| Resource balance | unspent food, wood and gold at the click, beyond what the click costs | under 100 each |
| No idle hands | seconds villagers stand idle | under 5 per villager |

Done when all of them pass on the tuning maps and on maps never used before.

## Stage 2: strategies on top

The first batch is ten openings. They're built in the order of this table, so each one reuses what the ones before it
proved. Defending and fighting are shared by all of them.

| # | Opening | Who | New skills it needs |
|---|---|---|---|
| 1 | Scout rush, 20 to 21 population | Poseidon | raiding with a few scouts, farms early |
| 2 | Archer rush, one range, then two | Artemis | archers without a break, gold on time |
| 3 | Men-at-arms into archers | Athena, Artemis | militia on the way up, a second unit type without a gap |
| 4 | Scouts into skirmishers, archers or cavalry archers | Poseidon, Artemis | scouting what the enemy makes, choosing the answer |
| 5 | Fast castle into a boom | all | **walls and gates**, extra town centres |
| 6 | Fast castle into knights | Poseidon | raiding and fighting in the Castle Age |
| 7 | Drush into archers or skirmishers | Athena, Artemis | a barracks in the Dark Age without slowing the click much |
| 8 | Drush into fast castle | Athena | 5 and 7 together |
| 9 | Fast castle into a unique unit | all, by civilization | castles, siege, monks |
| 10 | Water or hybrid: fire galleys, 19 population | later | docks, fishing, ships: a skill set of its own |

An opening is done when:

- its Feudal or Castle Age click is within 25 seconds of the limit for its build order, on average
- its first soldiers are out on time
- it beats the built-in AI on Hardest on 9 of 10 tuning maps and 9 of 10 held-out maps
- it doesn't fall apart when the first attack fails: villagers keep being trained, and a second army follows

### When the opening doesn't win: a late army to lean on

A rush that is survived ends in a long game, and there the AIs have no plan. In three long matches of the archer rush she held 1,300 to 2,900
food she couldn't spend at 45 minutes, once 8,150 at 55 minutes, and never reached the Imperial Age: archers and crossbowmen cost only wood and
gold. So every AI gets an army for the end of the game: **one main unit that costs gold, two trash units for when the gold runs low**.

- **Main unit:** the civilization's unique unit, unless it has something better. Every AI goes for it, Artemis too; she takes the arbalester where
  the unique unit isn't a ranged one worth having.
- **Skirmishers** are the constant: the first trash unit of all three AIs.
- **Hussars or halberdiers** as the second, by civilization. Hussars where they get all their upgrades: they can raid, which makes them worth far
  more. Halberdiers otherwise: they win head to head.
- **Siege** against buildings: rams, then trebuchets.

Which hussars are complete gets read from the game's data (hussar, bloodlines, husbandry, plate barding, blast furnace), not from memory. When
gold is short the trash carries the army, and what the enemy makes shifts the mix between the two.

Done when, from 30:00 on, less than 500 of each resource lies around on average, the Imperial Age comes before 42:00 in a long game, and she
doesn't lose a long game against PromiDE with more villagers than he has.

**2026-12-17, on to the others.** The user, after watching her win map after map: the archer rush is consistent enough to build the other openings, as the
games she loses are lost because she has nothing after the rush. So the 9 of 10 marks are measured for all ten openings at the end, not before the next
one begins. Each new opening still gets its one or two matches to look at first.

**2026-12-17, a roster and not a list.** The user: "We don't need to force styles we just want a nice rounded roster so we can play most civs". So an opening earns its place by what it
adds, and one that loses to another doing the same job goes. What the roster has to cover:

| For | Opening | Stands at |
|---|---|---|
| Archer civilizations | 3 men-at-arms into archers, 2 archer rush | both win |
| A strong unique unit | 9 fast castle into it | two wins on one map |
| Cavalry civilizations | 6 fast castle into knights, and the better of 1 and 4 | 6 has won once, 1 wins some, 4 not yet |
| Infantry civilizations | nothing of their own yet, 3 and 9 come closest | open |
| Booming civilizations | 5 fast castle into a boom | lost three times |
| Water | 10 | after the land ones |

The drushes (7 and 8) are out for now: 7 does what 3 does, slower, and 8 what 6 does, later ([experiment 64](experiments/064-drush.md)). Their militia were told
not to attack, though, so they get one more try with that fixed ([experiment 67](experiments/067-hitting-back.md)).

**2026-12-17, Zeus.** The user: rounding the edges of the built-in AI may be worth more than nine more openings of our own, if it can be relied on for 95% of the cases. So there's a copy of it, **Zeus**: every civilization,
every age, water too. It's kept whole in a repository of its own, which isn't public, because the files belong to Microsoft. [How it decides](docs/built-in-ai.md). The order of work:

1. **Baseline:** the untouched copy against the original, ten maps from both sides. About half of them won, or something is wrong with the copy or the test.
2. **What Extreme knows,** switched on for Hardest as well, against the original.
3. **One edge at a time,** from what it does wrong in matches and from what the user finds to abuse. A change stays when it beats the version before it and gets no worse against Artemis.

The openings above wait for that, except where Artemis is the sparring partner.

**Then a person tries to break them.** When the ten are done, the user plays against them, looking for ways to abuse
them. Each way becomes a test first. Then we tweak until it passes, and it stays in the suite.

After that: tower rush, castle drop, fast imperial.

### After the ten: unit by unit

Until all ten openings work, no work on handling single unit types: mangonels, kiting, knights against archers, crowds. What comes up in matches gets
noted here, and a match lost to it alone doesn't hold up an opening. What every army needs stays in scope: getting its orders, finding its way, keeping
out of town centre fire, going to the right place.

- Mangonels: dodge the shot, spread out, or run right up to them (34 skirmishers lost in one minute on map 2004).
- Mangonels with villagers repairing them: running up to one works, but not while it's being repaired (the user, watching). She runs up with seven shooters to each mangonel and only counts his
  soldiers, not the villagers next to it. To try: kill the repairers first, they have 25 to 40 hit points and no armour against arrows, or stay away when there are too many of them.
- Siege again: a group of 26 shooters shrank to eight in 25 seconds against eleven soldiers at 37:00 on map 2013 (20261217-211331); he had two siege weapons then.
- Knights against archers: 12 to 16 of them beat her shooters on map 2008, and 24 archers died to eleven in one minute on map 2014 (20261217-204815): she had counted six.

## Stage 3: they play each other

Strategies against each other, old versions included, to find patterns no one thought of
([how](experiments/README.md#arms-race)).

## Stage 4: civilizations

Where a civilization really plays differently, it gets its own settings: the Chinese start, for example, with extra
villagers and less food.

## Research: how far does the script language go?

The AIs are written in the game's own AI script. It runs for everyone without extra software, but it has no loops, no lists and
no path finding. Walls, good spots for buildings and careful micro would be easier in a full language. AoE2Control has Lua
for that, but then an AI only plays with that program running, and in multiplayer only with cheats on.

The question: where does the script really hold us back, and by how much? Three jobs, each done both ways and measured on the
same maps or drills:

| Job | Measured by |
|---|---|
| Walls for opening 5: close every gap around the base | gaps left, wood spent, minute it's closed |
| Where camps go | tiles from the near edge of the wood ([experiment 14](experiments/014-lumber-camp.md) is the script's result) |
| Kiting | soldiers killed for each archer lost ([experiment 17](experiments/017-kiting.md) is the script's result) |

If Lua wins by a lot, there are three ways on: play in Lua, let Lua do the sums and hand the answers to the script, or, since we
know the maps beforehand, do the sums outside the game and write them into the AI for that map. The last one needs no
extra software while playing.

**What the Lua reference says** (read 17 December 2026, AoE2Control 1.1.3, nothing tried yet):

- Lua can write goals into a running AI script (`SetGoal`, `SetGoals`), so "Lua does the sums, the script plays" is possible as it is.
  It needs a computer player and single player: it does nothing in multiplayer, not even with cheats.
- It has what the script lacks: the whole map tile by tile, paths (`CalculatePath`), a check whether a building fits (`CheckPlacement`),
  orders for single units, and waypoints.
- It isn't called every frame: at most every 0.1 second of game time, 1 second by default. And by default it gives one order per call,
  so kiting needs `Sequential Actions` off and a short `Update Interval`.
- It respects the fog of war, unless `Modules See Everything` is on.
- A path doesn't say whether the base is closed until the walls are explored and seen, and gates have to be counted as closed. To be checked.

Order of trying: camps and walls first, as goals for the script. Kiting after that.

## Parked until stage 2

A first version of the fighting rules exists and beats what we compared it with (experiments 1 to 4). It works, but
it's not proven part by part yet.
