# 17. Kiting

**Why:** the user saw Artemis's archers stand still while scouts and spearmen hit them. A player steps back while the archers
reload, and only stands still to shoot. Moving during the reload costs nothing.

**Hypothesis:** against spearmen, who are hardly faster, it saves most of the archers. Against scouts, who are much faster, it
helps less, because they catch up anyway.

**Change:** every time the AI thinks, archers within 5 tiles of an enemy who has to come close walk 4 tiles away from it, if they
shot at least 0.4 seconds ago and have more than half a second of reloading left. At home they walk towards the town centre.
Whoever can shoot, shoots.

**How it's played:** Artemis with kiting on and off against Poseidon, in two new drills on the ten tuning maps, 4 minutes each:
8 archers against 8 spearmen, and 8 archers against 8 scouts.

**Pass mark, set before the matches:**

- more enemy soldiers killed for each archer lost against spearmen, beyond luck
- not worse against scouts, beyond luck

## Result

Version `41b08e0`, 2 minutes per drill, batches `20261217-010348`, `-010718`, `-011051`, `-011423`
([spearmen](data/017-spears.csv), [scouts](data/017-scouts.csv)).

| Ten maps each | Standing | Kiting | Difference, 95% range | Better / worse / same |
|---|---|---|---|---|
| 8 spearmen: enemies killed | 12.6 | 12.3 | -1.0 to +0.4 | 4 / 5 / 1 |
| 8 spearmen: own soldiers lost | 0.3 | 0.3 | -0.5 to +0.5 | 3 / 3 / 4 |
| 8 scouts: enemies killed | 4.2 | 2.3 | **-3.2 to -0.8** | 1 / 8 / 1 |
| 8 scouts: own soldiers lost | 10.6 | 9.3 | **-1.9 to -0.6** | 9 / 1 / 0 |

**Verdict: didn't hold.** Against scouts it costs almost half the kills: they're faster, so every step back is a lost shot.
Against spearmen nothing changes, because the archers win that without losses either way. That drill was too easy to show
anything.

**Also confirmed:** 8 scouts beat 8 archers, and clearly. The user said so beforehand. So Poseidon should look for that fight
when there are no spearmen, and Artemis shouldn't leave home with as many archers as they have scouts.

**Part two, written before it's played:** kiting only against soldiers on foot, in a harder drill: 8 archers against 8
men-at-arms. Pass mark: more enemies killed or fewer archers lost, beyond luck, and neither of them worse beyond luck. If it
fails, kiting is switched off.

## Result of part two

Version `f415660`, batches `20261217-011839` (kiting) and `20261217-012213` (standing), [data](data/017-men-at-arms.csv).

| 8 archers v 8 men-at-arms, ten maps | Standing | Kiting | Difference, 95% range | Better / worse / same |
|---|---|---|---|---|
| Enemies killed | 7.2 | 7.8 | -1.3 to +2.9 | 4 / 5 / 1 |
| Own soldiers lost | 7.1 | 7.1 | -1.4 to +1.4 | 3 / 4 / 3 |

**Verdict: didn't hold, so it's off** (`kite 0`). The rules stay in, because there are two questions left:

- Does it work at 2 times speed? At 8 times, the script may get only a turn or two per game second, too few to step back and turn
  around in time.
- How well does it work in Lua, which decides every frame? That's the yardstick in [PLAN.md](../PLAN.md).
