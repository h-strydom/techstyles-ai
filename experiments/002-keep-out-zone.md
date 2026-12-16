# 2. A keep-out zone that's smaller, and only around a town centre she has seen

**Why:** in experiment 1, map 2007, Artemis killed 1 villager. She hadn't seen the town centre yet and guessed its place
about 10 tiles wrong, so her rule "leave anyone near the town centre alone" covered 10 villagers standing in the open.
Nobody shot for 35 seconds.

The zone was also too wide for its own targets. To hit a villager 7 tiles from the town centre, an archer stands 10 or 11
tiles out, and everyone within 10 was sent back. Twenty archers don't fit in that strip.

**Change:** no zone until the town centre is seen, and archers may stand 8 tiles from it instead of 10. The economy fixes
for the boar hunt and for upgrades that starved villager training are in this version too. They're measured by our own
villager losses and idle time, not by the attack.

**Pass mark, set before the matches**, against experiment 1 on `archers-attack`:

- more enemy villagers killed, beyond luck
- no more own soldiers lost under the town centre, beyond luck

## Result

Averages over the ten tuning maps at 8 times speed. Version `357ff18`. "Before" in
[data/002-archers-attack.csv](data/002-archers-attack.csv) is experiment 1's Artemis.

| `archers-attack` | Experiment 1 | This version | Difference, 95% range | Maps better / worse / same |
|---|---|---|---|---|
| Enemy villagers killed | 6.5 | 6.8 | -2.6 to +3.0 | 5 / 3 / 2 |
| Own soldiers lost | **1.8** | 12.5 | +8.0 to +13.6 | 0 / 10 / 0 |
| Own soldiers lost under the town centre | **0.4** | 11.6 | +8.5 to +14.0 | 0 / 10 / 0 |
| Own villagers lost | 1.0 | **0.0** | -1.8 to -0.2 | 4 / 0 / 6 |

The raid was played with the same version, and is compared with Naga here because experiment 1's boar losses hid it
([data/002-scout-raid.csv](data/002-scout-raid.csv), "before" is Naga):

| `scout-raid` | Naga | This version | Difference, 95% range | Maps better / worse / same |
|---|---|---|---|---|
| Own villagers lost | 0.1 | 0.4 | 0.0 to +0.6 | 0 / 3 / 7 |
| Enemy soldiers killed | 2.6 | **4.4** | +0.6 to +3.0 | 6 / 1 / 3 |
| Seconds villagers worked next to raiders | 31 | **6** | -47 to -6 | 8 / 2 / 0 |
| Own villager idle seconds | **92** | 121 | +17 to +41 | 1 / 9 / 0 |

**Verdict: failed.** No more villagers killed, and over ten archers more lost per match, on every map.

**Why:** the built-in AI does hide its villagers when archers come within the town centre's range. In the one match we
traced, 11 or 12 people went inside and it killed 4 or 5 archers in about ten seconds, twice. In experiment 1 it looked
as if nobody ever went inside, but only because Artemis never came that close.

**Kept:** no zone around a guess, and the boar fix, which worked (no villagers lost at home). **Undone:** 8 tiles; it's 10
again.

**Seen on the way:** archers only see about 6 tiles. Late in that match 10 to 15 villagers worked within 14 tiles of her
and she walked past. That's experiment 4.
