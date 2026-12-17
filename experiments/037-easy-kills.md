# 37. Villagers in the open

**Seen** by the user, with a screenshot: "we're also tunnel visioning on the enemy base and just leaving 10s of villagers in the open ripe for killing".

**The recording agrees** (`passed.py` in the harness, `20261217-092742`, map 2013). In minutes 32 and 33 the largest clump of archers had on average 9.6 villagers within 14 tiles, away from
any town centre or tower, for 104 seconds. For 76 of those most of them aimed at nobody. At 33:08 seven archers stood with 16 villagers within 8 tiles.

**Causes:**

1. At 32:51 eleven new archers joined the group, at home. The group's place is its middle archer, so that was at home now, and she only looks for villagers within 14 tiles of it.
   The seven out there got the order to walk back.
2. At 33:47 she went home because his whole army was larger. On the way nobody shoots.
3. Archers waiting at home only look at soldiers. His lumberjacks worked 40 tiles from her town centre.

**Change** (`easy-kills 1`, `easy.per`): villagers within 12 tiles of our archers furthest forward are shot, whatever else the group was told, unless there are two soldiers within 14 tiles
or a tower or town centre within 16. With nobody out there, five or more archers waiting at home go for villagers within 45 tiles of her town centre, with the same exceptions.

**Pass mark, set before the matches:** seconds with villagers in reach and most archers aiming at nobody at least halved, and more villagers killed, with a 95% range that leaves out 0. Ten maps.
No more soldiers lost under a town centre or tower.

## Result

**First look: little chance to.** Version `09a310a`, villagers killed 3 and 2. On map 2009 the largest clump had free villagers in reach for 49 seconds and aimed at nobody for 12 of them. On map
2013 that was 302 seconds and 156, so there it still happens half of the time. To look into.
