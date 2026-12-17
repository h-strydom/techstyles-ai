# 36. Spearmen as bodyguards

**Seen** by the user, with a screenshot: "getting mauled by knight when you have spears 6 tiles away".

**The recording agrees** (`spears.py` in the harness, `20261217-092742`, map 2013, up to 31 minutes). From 26:00 to 32:00 a spearman with a knight within 12 tiles stood still for 309
seconds, all spearmen together, and went for a knight for 259.

**Cause:** spearmen belonged to nobody. The rules at home only look within 30 tiles of her town centre, and the rules of the front group only know archers.

**Change** (`escort 1`, `escort.per`): knights and scouts within 16 tiles of the spearmen are theirs, anywhere but under his town centre. With none around, and knights or at least
three scouts seen, they walk along with the archers.

**Pass mark, set before the matches:** seconds standing still next to a knight at least halved, and more knights killed for each archer lost. In a drill first (12 archers and 6
spearmen against 6 knights, ten maps), with a 95% range that leaves out 0.

## Result

**First drill: no good, twice.** Version `765a630`, maps 2004 and 2005 (`20261217-093241` without, `20261217-093326` with).

- Map 2005: the knights stood 8 to 10 tiles from the spearmen, and nobody of ours ever saw them. Nothing happened, with or without. Now they stand in the archers' way, 24 tiles from his town
  centre.
- Map 2004: the spearmen went for the knights in both versions. With the new orders they then followed the archers up to his town centre, attacked houses and lumberjacks there, and
  three of six died. Now they stay five tiles behind the archers.
