# 31. Chased off? Work somewhere else

**Seen** by the user: fleeing saves the villagers, but "it cost her idle time in almost her entire economy, if they push you off gold, then just go somewhere else,
trade for a bit of gold if we need to go up, but otherwise redistribute".

**The recordings agree** (`walking.py`, batch `20261217-074730`): with raiders within 25 tiles her villagers are idle or walking 42 to 57% of the time, against 28 to 38%
in quiet times. On map 2013 that went on for 582 seconds. The built-in AI's, on four maps: 25 to 43% against 25 to 32%.

**Change** (`work-on 1`):

- whoever is near a raider and more than 8 tiles from the town centre goes to cut wood at our camp closest to home that has no enemy within 14 tiles;
  only those next to the town centre go inside
- enemies within 14 tiles of our mine: nobody mines until 45 seconds after that, they go to wood
- with `pivot 1`: 1000 food and less than 250 gold at the size for the Castle click: a market, and sell food

**Pass mark, set before the matches:** off work during raids at least 10 points lower, with a 95% range that leaves out 0, and no more villagers lost. Ten maps.

## Result
