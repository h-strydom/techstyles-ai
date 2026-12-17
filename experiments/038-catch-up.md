# 38. An age behind

**Seen in the recordings** of two matches with all the rules of experiments 29 to 37 on (`09a310a`, `20261217-093748` map 2009, `20261217-094223` map 2013). No win. On map 2009 she lost
109 soldiers for 28. At 25:59 she had 24 soldiers against 20, all skirmishers on both sides, and by 28:16 she'd lost 34.

**Equal numbers weren't equal** (`duel.py` in the harness):

| | Map 2009 | Map 2013 |
|---|---|---|
| He reaches the Castle Age | 24:17 | 22:57 |
| She does | 29:52 | 28:03 |
| His skirmishers are elite from about | 24:00 | 24:00 |
| Hers are | 34:31 | never |
| Her gold at 24:00 | 822 | 1021 |

**Causes:**

1. While pressed she doesn't save for the Castle Age, and gold is no use for skirmishers, so it piles up.
2. The crossbow counted skirmishers as archers: she bought it at 30:35 and 28:48 without any archer.
3. The elite skirmisher waited for 130 wood, and new skirmishers took the wood first.

**Change:**

- always: the crossbow needs six archers, and with six skirmishers the ranges stop until the elite skirmisher is paid for
- `catch-up 1`: pressed by skirmishers, with 300 gold and enough villagers, she saves for the Castle Age anyway, and skirmishers only get the wood above 200. When he is in the Castle Age and
  she isn't, the group comes home and nobody leaves

**Pass mark, set before the matches:** she reaches the Castle Age at most two minutes after him, the elite skirmisher comes within two minutes of that if she has six skirmishers, and killed
minus lost goes up with a 95% range that leaves out 0. Ten maps. First maps 2009 and 2013, to see whether it behaves.

## Result

**First look: much better on map 2009, but no catching up.** Version `7598cba`, against the matches with every rule except this one:

| | 2009 before | 2009 now (`20261217-094923`) | 2013 before | 2013 now (`20261217-095356`) |
|---|---|---|---|---|
| Soldiers killed | 28 | 74 | 42 | 51 |
| Soldiers lost | 109 | 56 | 61 | 78 |
| Castle Age, after his | 5:35 | 7:40 | 5:06 | 6:20 |
| Elite skirmisher | 34:31 | 31:57 | never | never |

- On map 2009 she stayed home with 13, left at 31:07 with 40, and had the upgrade a minute later. Killed minus lost was above 0 for the first time against this opponent: +18. No win.
- On map 2013 she left eleven seconds after the Castle Age came, without the upgrade. 39 soldiers, 40 lost in two and a half minutes. Now she waits until it's there.
- The Castle Age came even later, because of food: experiment 39.
