# 3. Going in under an empty town centre

**Why:** in experiment 1 about two thirds of the enemy's villagers worked within 7 tiles of their town centre, where
Artemis left them alone, and nobody was inside it. An empty town centre shoots one arrow at a time. A human with 20
archers would go in, kill, and leave.

**Change:** a group of 12 or more goes in when at most 3 enemy soldiers are near and at most 3 people are inside. It
comes out when that changes, or after losing 5 archers, and then stays out for 60 seconds.

**Added after experiment 2, before this one was played:** the built-in AI does hide its villagers, within seconds, so we
now expect this to fail. We play it anyway: the rule to leave when people go inside might be quick enough.

**Pass mark, set before the matches**, against the same version without the dive on `archers-attack`:

- more enemy villagers killed, beyond luck
- at least 4 more enemy villagers killed for each extra archer lost

## Result

Batch `20261216-215340` (with the dive) against `20261216-214134` (without), both at version `e19a9ab`, ten tuning maps,
8 times speed ([data/003-archers-attack.csv](data/003-archers-attack.csv)).

| `archers-attack` | Without | With the dive | Difference, 95% range | Maps better / worse / same |
|---|---|---|---|---|
| Enemy villagers killed | 6.7 | 4.8 | -5.6 to +1.1 | 4 / 6 / 0 |
| Own soldiers lost | 1.3 | 10.6 | **+8.4 to +10.1** | 0 / 10 / 0 |
| Own soldiers lost under the town centre | 0.4 | 9.4 | **+8.0 to +10.0** | 0 / 10 / 0 |

**Verdict: didn't hold.** Nine more archers lost on average, and worse on all ten maps, with no more villagers killed.
The villagers are inside the town centre before the archers have killed anyone, and an occupied town centre shoots far
more arrows. Leaving when they go inside is too late.

The dive stays off for the Feudal Age. It may be worth a new experiment with knights, or with armour against arrows.
