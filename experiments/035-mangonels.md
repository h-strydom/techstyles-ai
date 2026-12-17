# 35. Mangonels

**Seen** by the user: "mangonel micro is going to be key, it did take a few heavy shots."

A mangonel throws at a spot, slowly. A good player steps aside when it has fired, and walks back to shoot.

**To find out first, in a drill** (14 archers against 2 mangonels and 4 skirmishers): how many archers does one shot cost, and can the script see in time that it has fired? It can
ask any object how long until its next attack, but whether that works for an enemy's is unknown. If it can't, this is a job for Lua, which sees the stones in the air.

**Then, one at a time:**

1. Step aside: four tiles across the line of fire right after a shot.
2. Archers don't shoot at mangonels while there's another target: an arrow does very little to one.
3. Spearmen and scouts go for mangonels first.

**Pass mark, set before the matches:** archers lost to mangonels in the drill at least halved, with a 95% range that leaves out 0, and no fewer enemies killed.

## Result
