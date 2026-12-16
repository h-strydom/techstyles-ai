# Plan

One thing at a time, each part tested and proven before the next is built on it. Nothing is taken over from other AIs;
they're at most an opponent to fill the other seat.

## Stage 1: reach the Feudal Age perfectly

The same for every AI. Each skill has its own check, over many maps, and stays in the test suite after it passes.

| Skill | Check | Pass mark |
|---|---|---|
| Never stop training villagers | seconds the town centre stands still before the click | under 15 |
| Click up on time | game time of the Feudal click, 21 villagers (the rules allow 7:55) | 8:20 or sooner on average, never after 9:00 |
| Luring | both boars brought in, villagers lost | both, none lost |
| Sheep | found and brought home before the first ones run out | no gap in food |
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
