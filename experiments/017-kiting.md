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
