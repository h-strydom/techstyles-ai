# 11. Helping with a boar only when it has arrived

**Why:** in the first match of experiment 6, on map 2004, six villagers left for the first boar while it was still 18 tiles
away and nobody had hit it. They killed it 11 tiles from the town centre, and then eight of them carried its meat that
far, for two minutes. The rule that calls for help asks the game how far the nearest live boar is, and other scripters
report that this answer is often wrong. The second boar on the same map went as it should: one villager fetched it, and
the others joined when it was 5 tiles away.

**Hypothesis:** measured directly, the distance is right, so helpers stay at work until the boar is there, and boars are
killed at the town centre.

**Change:** `boar-helpers-wait=1`: look for a live boar within 8 tiles of the town centre, and only then send help.

**How it's played:** like [experiment 6](006-opening.md), against both its batches.

**Pass mark, set before the matches:**

- fewer boars killed more than 8 tiles from home or left alive, beyond luck
- no more villagers lost than before, beyond luck
- the Feudal click isn't later, beyond luck

## Result

**Stopped after two matches**, batch `20261216-232844`, version `d20becd`. The user pointed out that the opening it tested
was about to be replaced, so the rest would have told us nothing new. No verdict. The switch is tested again on top of the
new opening.
