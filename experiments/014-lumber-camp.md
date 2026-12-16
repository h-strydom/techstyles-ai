# 14. Where the first lumber camp goes

**Why:** the user saw it on the far side of the wood, twice. Left to the game it stood 21 to 25 tiles from the town centre in
most openings, with the nearest real wood (10 or more trees within 4 tiles) only 11 to 14 tiles away. Every trip back home
and every villager sent there later walks those extra tiles.

**Hypothesis:** the game can be steered, and the near side is always possible.

**Change:** we look for the nearest tree with 10 others within 4 tiles ourselves, ring by ring. Four ways to get the camp
there, in matches of 4 minutes.

**Pass mark:** what stands closest to the near edge on two maps, both seats, wins. It's a choice between ways of doing it, not
proof that it helps: that comes from [experiment 12](012-nineteen-villagers.md).

## Result

Versions `ac86ef8` to `b1b5a18`. Tiles from the town centre; the nearest wood is at 14, 12, 13 and 12:

| Way | 2000 P1 | 2000 P2 | 2001 P1 | 2001 P2 |
|---|---|---|---|---|
| the game's choice, at most as far as the near edge | 18 | 10 | 25 | 11 |
| the same, with the general town size smaller too | 21 | 10 | 25 | 11 |
| our spot, exactly | 13 | 9 | 17 | 10 |
| **our spot, with a margin of 4** | 13 | 10 | 18 | 11 |

**Verdict:** our own spot. Exactly on it, the camp stood a tile away from the trees every time and villagers moved more, so
it gets a margin of 4. At 2001 P1 the scout hadn't seen the nearest wood in time.
