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

One at a time, each built on stage 1: archers (Artemis), scouts (Poseidon), men-at-arms (Athena), then fast castle, tower
rush, castle drop, fast imperial. Defending and fighting are shared by all of them.

When someone finds a way to abuse an AI, it becomes a test first. Then we tweak until it passes, and it stays in the
suite.

## Stage 3: they play each other

Strategies against each other, old versions included, to find patterns no one thought of
([how](experiments/README.md#arms-race)).

## Stage 4: civilizations

Where a civilization really plays differently, it gets its own settings: the Chinese start, for example, with extra
villagers and less food.

## Parked until stage 2

A first version of the fighting rules exists and beats what we compared it with (experiments 1 to 4). It works, but
it's not proven part by part yet.
