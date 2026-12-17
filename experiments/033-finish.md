# 33. Finishing a won match

**Seen** by the user, watching map 2009: "it almost won that match". It pivoted correctly, and back to archers when knights came out. "The fight issues were walking into TC
fire (although not the main TC) and constantly walking through tower fire in the middle of the bases."

**The recording agrees** (`20261217-091653`, version `392d782`). From 22:08 on he had fewer than five soldiers for 12 minutes and 32 seconds. At 30:13 it was 27 soldiers against 3,
three minutes later she'd lost 29: 25 to a town centre, 26 in reach of one or of a tower (`tcdeaths.py`). 47 of the 76 soldiers she lost in the match fell like that.

**Three causes:**

1. She knew one enemy town centre. He had built a second, 19 tiles from the first.
2. `ignore-tower 5` let a party of five walk past an empty tower. That's a setting of ours, from experiment 25.
3. Nothing said "end it". She grew: a third range, a stable, farms. No workshop.

**Change:**

- always: other town centres count like towers, nobody stays within 11 tiles, and a big party doesn't ignore them
- `ignore-tower 999`: never past a tower
- `finish 1`: their army counts for 4 or less and ours for 10 or more: save for the Castle Age at once, one town centre, no stable, no third range, and then the workshop and
  two rams before any archer

**Pass mark, set before the matches:** soldiers lost under a town centre or tower at least halved, with a 95% range that leaves out 0, and more matches won. Ten maps. First maps 2009 and
2013, to see whether it behaves.

## Result
