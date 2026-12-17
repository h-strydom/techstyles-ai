# 20. All on one target, or everyone the closest?

**Seen** in [experiment 19](019-same-order.md): with many archers on one target, the back row pushes forward instead of shooting.

**Hypothesis:** fights between soldiers go better when every archer takes the enemy closest to them (attack-move, `charge 1`) than when the
group shares one target per 7 archers (`focus 7`). Smaller shares (`focus 3`) are in between.

**Test:** a new drill, `archers-v-archers`: 12 archers 26 tiles from the enemy's town centre against 12 archers at home. Ten tuning
maps, 2 minutes, three ways: `charge 1`, `focus 7`, `focus 3`.

**Pass mark, set before the matches:** against `focus 7`, the difference between enemy soldiers killed and own soldiers lost gets better
by at least 2, and its 95% range doesn't include 0. If both pass, the best one wins.

## Result

Version `fddab46`, batches `20261217-033226` (`focus 7`), `20261217-032853` (`charge 1`, [data](data/020-charge.csv)) and
`20261217-033604` (`focus 3`, [data](data/020-focus-3.csv)).

| Ten maps | `focus 7` | `charge 1` | `focus 3` |
|---|---|---|---|
| Enemy soldiers killed | 14.3 | 14.1 | 12.7 |
| Own soldiers lost | 4.7 | 7.2, **+0.5 to +4.2** | 4.8, -3.3 to +3.3 |
| Killed minus lost | 9.6 | 6.9, -5.5 to +1.4 | 7.9, -5.5 to +2.0 |
| In range while aiming | 74% | 82% | 53% |
| Damage per second of aiming | 1.08 | 1.10 | 0.75 |

**Verdict: didn't hold.** Attack-move gets archers in range more often, but two or three more of them die: nobody finishes off an
enemy quickly, so more of them keep shooting. One target per seven archers stays.
