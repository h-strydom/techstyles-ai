# 59: houses and production are the wall

**Question.** How much wall does a base need, and how much of it can houses and production be?

**Method.** The shortest wall around a base is a minimum cut: the town centre and its farms, the nearest gold, the berries and the first two
woods inside, everything beyond 34 tiles outside. Trees, mines and buildings block the way for free. Measured on ten recorded matches of the
archer rush (maps 2004-2013). Then the same buildings at the same minutes again, but every house after the first two and all production on the
spot that shortens what's left of the line most.

**Result, on recordings.** Palisades still needed to close the base, average of ten maps:

| Minute | As played | Houses and production on the line |
|---|---|---|
| 12:00 | 48 | 42 |
| 18:00 | 52 | 32 |

At 18:00 the houses stand 11 to 14 tiles from the town centre on average. Every house saves two palisades. Best map 15 left, worst 53.

**Not known yet.** What the longer walk costs the builders, whether houses on his side get attacked, and whether buildings that only touch at a
corner really stop everybody. Setting `lua-walls`, off by default. To be played: one match, then ten maps against the same ten without it.

**Check matches** (map 2013, Ethiopians against PromiDE, `walls 2`). Three were played before it behaved:
1. Houses didn't go on the line: the script's signal was only read at `walls 1`.
2. The second range was placed over a farm that nobody had started, and lost. The game doesn't count unbuilt foundations, so the builders now do.
   Production stood in a heap behind the front, and there was a hole on both sides of the gate.
3. Barracks, gate, range, five houses, range, two houses and the blacksmith formed one line. The gate was placed at 17:08, the last palisades
   were ordered at 20:22, and at 21:08 the game found no way in. So buildings that only touch at the corners do hold. She was ahead 18 soldiers
   to 2 when it was stopped.

Still open: the second range stood at 16:14, against 12:24 and 13:46 in the two matches without walls on this map. One match can't say whether
the walls cause that.

**First map of ten: lost, batch stopped** (map 2004, 18 villagers and a hopeless army at 43:00; without walls she won this map at 32:54).
- Between 20:00 and 23:00 eleven builders were lost, each sent to a site with 8 to 16 archers beside it. Nothing looked for enemies there.
- The barracks and first range stood 16 and 18 tiles from home instead of 11. The barracks was up 50 seconds later, the mine over two minutes.
- 21 lumberjacks shared one camp until 18:23: farms kept taking the wood for the second one.

Changed: no site and no way there within reach of two of his soldiers, unless more of ours are there, and builders are called back. Barracks and
first range within 14 tiles. Farms wait for a lumber camp that's due (`camp-due`). Next: this map again, then the ten.

**Map 2004 again:** 45 villagers and 26 soldiers against 30 and 2 at 24:00, no villager lost, wall closed at 23:56 without a hole. He clicked up two
minutes late and never came, so the safe builders weren't tested by him. The second range stood only at 17:42: farms took its wood while 250 food lay
around. Farms now wait for it from 150 food on.

**Ten maps, first part:** 2004 won at 30:48 and 2005 at 31:36, both with one soldier or none left on his side. 2006 stopped at 19:00 as hopeless: no
lumber camp was ever built. The scout rode past the woods, knew 29 trees when it left for his base at 3:00 (50 and 120 in two earlier matches), and
only a wood with 14 trees close together counted. Now the scout stays until it has seen one, at most until 5:30, and after 3:30 a thin wood will do.
The batch goes on from 2006 with that.

**From map 2006 on:** 2006 won at 30:54 and 2007 at 34:12. 2008 stopped at 34:00, losing (26 archers and skirmishers against 19 knights): she had
walled herself in.
- The army's own route planning took the closed gate for a wall. Twelve soldiers stood behind the palisades from 26:15 to 29:00.
- Houses and ranges had filled the front, so the gate came 20 tiles round the side.
- New lumber camps outside pulled a second, wider ring around everything. Its gate was still the old one, now in the middle of the base.

Changed: the army's map knows our gates and our walls. The spot for the gate that faces him is kept free before the first building goes on the line, and
a second gate comes on the far side. What the wall goes around is fixed once the first gate is ordered. No palisade goes up while no gate leads out. On ten
recorded maps the test now finds a way out through a gate and no other hole, also with a camp added outside later. Next: 2008 again.

**2008 again** (20261217-180525): won at 32:10. The gate facing him was ordered at 19:56, a second one at 22:44, closed at 25:14 with no hole, and no
soldier got stuck inside. Seen on the way: four guards, two on each side of his town, all got the order "straight to the gold" that was right for the two
already there, so the others walked past his town centre (140 soldier seconds within 8 tiles of it, all in minutes 27 and 28). Now every lot that stands
together gets its own way, also reinforcements and whoever goes home. Next: 2009 to 2013.

**2009 and 2010** (20261217-181749): 2009 won at 35:36; 2010 stopped at 20:49. Neither counts for the comparison: reinforcements got no orders. The new
function that gives every lot its own way had the same name as an older one, so those calls did nothing. Soldiers who weren't with the main group stood
where they were, one for over 16 minutes. Also found and changed:
- The army's map let soldiers through the corner where two buildings touch. Four archers stood there from 14:08 to 16:20. Now it checks tile by tile.
- The straight line, the last resort when no route is found, may no longer lead through his town centre's fire.
- On 2010, right after a won fight next to his ranges at 15:14, she left for an empty gold 40 tiles from them and was at his real one at 17:00. Once one
  of his production buildings or his town centre is known, resources far from them count for less.
- He had mangonels again later on. Not addressed; first see what they do to an army that gets its reinforcements.

Next: 2010 again, then the rest.

**2010 again** (20261217-183039, stopped at 28:40): reinforcements come now, no time at all under his town centre, and after the first fight straight to
his real gold. Two new faults, both about getting around:
- From 19:42 to 21:06 eight stood at his gold and eleven at the front, 21 tiles apart. The eight waited for those behind, and those behind were put
  into new lots at random every three seconds, so they formed up again and again. Two of his knights found five archers alone. Now the lots are fixed,
  and the wait is twelve seconds at most.
- The siege workshop stood right outside the front gate, so everybody jammed there or took the gate at the back. The game's script had placed it, and it
  doesn't know about gates. Lua now places the siege workshop, the market and the university too, and six tiles on both sides of every gate stay free.

Next: 2010 once more with both.

**2010 once more** (20261217-184326): won at 32:06. Closed with no hole, the gates clear, no halves waiting for each other, no time under his town centre.
What was left: with six to eight soldiers she walked to and fro between his gold and the wood camp behind his town from 15:11 to 20:33, as only twelve
or more left a guard behind. His miners came back each time, and he reached the Castle Age. Now fewer than eight all stay at his working gold, and from
eight on four stay there and the rest goes on. Villagers next to his gold count as his gold. In the simulator this makes no difference (45 lost and 162
killed instead of 46 and 171, his gold work 12669 instead of 12232 seconds), so matches have to show it. Next: 2009 and 2011 to 2013.

**Where this stands** (2026-12-17): with walls she won 2004 to 2007, 2008, 2009 (35:12) and 2010, each with the version of that moment, after faults found on
the way were fixed. The run of one version over ten maps, and the same without walls, wait until the other openings are built.
