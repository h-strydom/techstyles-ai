# 23. Don't leave home with the smaller army

**Seen** in batch `20261217-042044` (archers against the built-in AI on Hardest, maps 2006 and 2007). She leaves as soon as 8 archers are
waiting, without knowing how many the enemy has:

| Map 2007 | Leaves with | Their soldiers | What happened |
|---|---|---|---|
| 15:50 | 8 | 9, and 13 a minute later | Turns back at 16:56; 14 soldiers dead by 18:03 |
| 22:40 | 10 | 12, and 15 a minute later | Turns back at 23:28; the enemy follows her home, at least 11 dead by 24:32 |
| 30:43 | 13 | 23 | Town lost |

On map 2006 it went the same way four times. `start-odds` ([engage.per](../ai/Techstyles/engage.per)) comes too late: by the time she
sees that they're stronger, they're close enough to shoot her all the way home.

**Change:**

- `go-odds 100`: she leaves only with at least as many as their whole army. Each skirmisher of theirs counts for 1.8.
- `stay-odds 130`: on the way, with nobody near, she comes home when their army is stronger than 1.3 times hers. (Until `c28b5a0` this was
  written the wrong way round, and she left and turned back every three seconds.)
- The number comes from the game, which tells an AI how many soldiers the other side has, seen or not. AI tournaments allow this.

**Guess:** she loses far fewer soldiers, and gets to the Castle Age because she isn't replacing them.

**Test:** first maps 2006 and 2007, 35 minutes, to see that it does what it should. Then ten tuning maps, 30 minutes, with and without.

**Pass mark, set before the matches:** "enemy soldiers killed minus own lost" goes up, with a 95% range that leaves out 0.

**Risk:** against an enemy who always has more she never leaves, and an archer rush that stays home isn't one. If that happens on most
maps, the opening has to be faster, not braver.

## Result

**First look, two maps** (`20261217-064541`, AI version `d3ff7a1`, 35 minutes). The rule does what it should: she never leaves with the smaller army,
and 39 and 67 soldiers died instead of 72 and 80. But both matches are still far behind at the end, and the risk above came true on both
maps: the enemy's army was always the stronger one, so she stayed home for all 35 minutes. On map 2007 she lost 64 villagers there.

So counting isn't enough; she needs a bigger army. The ten maps wait until [experiment 24](024-upgrades-first.md) is done.
