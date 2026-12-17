# 15. The house nobody builds

**Seen:** batch `20261217-001337`, map 2005. Artemis had 14 villagers at minute 5 and 14 at minute 20, with 500 wood and 1400
food unspent. She had room for 15 people and never built a third house.

**What happened:** the game counted a third house as ordered, so our rule waited for it, forever. Why nobody built it isn't
known. The user thought an order of theirs by hand might have caused it, but in the next match on the same map it happened
again, at the same 14 villagers.

**Change:** too little room for 20 seconds clears the order and gives it again. The chat says so (`house: stuck, cleared`),
so we can count how often.

**Pass mark:** no match in which an AI stays without room for more than 30 seconds, over the ten tuning maps.

## Checks

| Batch | Version | Seen |
|---|---|---|
| `20261217-001913`, 2 matches | `51e2244` | Stuck once, on map 2005, cleared after 40 seconds, and Artemis played on normally. 20 seconds without room, so now it's cleared after 20. |
| `20261217-003344` | `4362bd8` | An older version, untouched by anyone, also stopped at 14 villagers on map 2005. So the bug was there all along. |

## Result

Batch `20261217-004614`, 20 openings on the ten tuning maps. The longest any AI went without room was 8 seconds.

**Verdict: passed.** Clearing the order after 20 seconds without room fixes it.
