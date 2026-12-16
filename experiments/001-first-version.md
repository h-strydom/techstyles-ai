# 1. Does the first version fight better than Naga?

**Why Naga:** a strong, well-known community AI. In our recorded matches it got far ahead in archers, then often chased
villagers under the town centre, lost the army and sat still for ten minutes.

**What's different in Artemis:** her archers move as one group, shoot soldiers first and villagers second, share out
their targets 7 to one, and leave anything within 7 tiles of the enemy's town centre alone. Anyone who ends up within 10
tiles of it walks out again.

**Pass mark, set before the matches:**

- `archers-attack`: more enemy villagers killed and fewer own soldiers lost than Naga, both beyond luck.
- `scout-raid`: no more villagers lost than Naga.

## Result

Averages over the ten tuning maps at 8 times speed, Naga first. Version `2456cbf`. Every map's numbers are in
[data/001-archers-attack.csv](data/001-archers-attack.csv) and [data/001-scout-raid.csv](data/001-scout-raid.csv), where
"before" is Naga and "after" is Artemis.

| `archers-attack` | Naga | Artemis | Difference, 95% range | Maps better / worse / same |
|---|---|---|---|---|
| Enemy villagers killed | 0.4 | **6.5** | +4.1 to +8.1 | 9 / 0 / 1 |
| Own soldiers lost | 5.0 | 1.8 | -6.0 to 0.0 | 7 / 3 / 0 |
| Own soldiers lost under the town centre | 3.0 | **0.4** | -4.3 to -0.7 | 7 / 2 / 1 |
| Own villagers lost | **0.0** | 1.0 | +0.2 to +1.8 | 0 / 4 / 6 |

| `scout-raid` | Naga | Artemis | Difference, 95% range | Maps better / worse / same |
|---|---|---|---|---|
| Own villagers lost | **0.1** | 2.3 | +1.5 to +2.9 | 0 / 10 / 0 |
| Enemy soldiers killed | 2.6 | **4.1** | +0.3 to +2.8 | 6 / 2 / 2 |
| Seconds villagers worked next to raiders | 31 | **5** | -48 to -6 | 8 / 2 / 0 |
| Own soldiers lost | 0.9 | 1.5 | -0.4 to +1.7 | 2 / 6 / 2 |

**Verdict: half passed.**

- The attack is far better: 16 times the villagers for fewer archers. But the range for own soldiers lost touches 0, so
  that half of the pass mark isn't met.
- The defence **failed** its pass mark, though not because of the raid. All 33 villagers she lost, in both drills, died
  with no enemy near, nearly all on top of her own town centre: a villager lures a boar there, and nobody helps.
- Against the scouts themselves she lost no villager, and got them out of the way sooner than Naga.
- Her villagers also stood idle about 30% longer than Naga's.

**Next:** the boar, and map 2007, where she killed only one villager ([experiment 2](002-keep-out-zone.md)).
