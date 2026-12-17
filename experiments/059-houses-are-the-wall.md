# 59: houses and production are the wall

**Question.** How much wall does a base need, and how much of it can houses and production be?

**Method.** The shortest wall around a base is a minimum cut: the town centre and its farms, the nearest gold, the berries and the first two
woods inside, everything beyond 34 tiles outside. Trees, mines and buildings block the way for free. Measured on ten recorded matches of the
archer rush (maps 2004-2013). Then the same buildings at the same minutes again, but every house after the first two and all production on the
spot that shortens what's left of the line most.

**Result, on recordings.** Palisades still needed to close the base, average of ten maps:

| Minute | As played | Houses and production on the line |
|---|---|---|
| 12:00 | 48 | 42 |
| 18:00 | 52 | 32 |

At 18:00 the houses stand 11 to 14 tiles from the town centre on average. Every house saves two palisades. Best map 15 left, worst 53.

**Not known yet.** What the longer walk costs the builders, whether houses on his side get attacked, and whether buildings that only touch at a
corner really stop everybody. Setting `lua-walls`, off by default. To be played: one match, then ten maps against the same ten without it.
