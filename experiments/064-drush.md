# 64. Drush: into archers, and into a fast castle

**Question:** does a barracks in the Dark Age with three militia pay for what it delays? Openings 7 and 8.

**How:** the barracks from ten villagers on (four cut wood instead of three), three militia before the Feudal Age, which go for his lumberjacks and miners and join the archers later
(`army.lua`, as in experiment 62). Then opening 3's ranges and archers (7), or the fast castle into knights of experiment 63 (8).

**Setup:** opening 7 with Artemis (Ethiopians), opening 8 with Poseidon (Byzantines), map 2013 to look at, then 2014 and 2015.

**Pass:** the third militia before 8:30; the click no more than 60 seconds later than in openings 3 and 6 (7:17 and 9:22 there); and at least as many villagers killed as militia lost by 12:00.

## Match 1: won, but not by the drush (into archers)

Map 2013, 20261217-210908, AI 808007f, won at 33:06 with 58 villagers and 39 soldiers against 19 and none. Eleven archers and two skirmishers lost.

The barracks stood at 8:44 and the militia came at 9:06, 9:27 and 9:48, against a mark of 8:30. They met six of his, two of them died, and they killed nobody. So this was opening 3 once more, with the click 29 seconds later
(7:46 instead of 7:17). The archers won it, as they do there.

**Why so late:** four lumberjacks from 4:00 on, and of their wood the mill went first (100) and then two houses.

**Changed:** six on wood, and the barracks before the mill unless there are sixteen villagers already.

## Match 2: lost to camels (into a fast castle, opening 8)

Map 2013, 20261217-212531, AI 44a744d, lost at 54:00. Byzantines on both sides. The third militia at 9:24, the click at 10:02, the Castle Age at 19:27, three knights by 20:28.

His camel riders showed at 27:11. Over the whole match 26 of our knights died, against 20 knights and 12 camels of his; from 29:00 to 33:59 it was ten of ours for one knight and one camel. She went on training knights all that time.
The user saw it as it happened. Two causes:

- **Lua took a camel for a knight**, so every estimate of those fights was wrong. Worse: the game keeps the first type of a line after an upgrade. His crossbowmen counted as archers, his elite
  skirmishers as skirmishers.
- **The script never asks whether knights are still worth it.** The opening says six, so there were six.

**Changed**, on the user's suggestion: a [threat matrix](../docs/threats.md) of every unit against every other, from the game's own numbers. Lua now tells upgrades apart by their hit points, uses those numbers in every
estimate, and tells the script what knights, archers, skirmishers and spearmen are worth against the army it knows of. Below 70% no more knights, below 40% no more than five skirmishers.

The formula names the same winner as simulated fights in 64 of 66 pairings. It doesn't know about running away and shooting, so archers against anyone on foot are better than it says.

## Match 3: the militia in time, the rest late (into archers)

Map 2013, 20261217-223642, AI 9673a8f, won at 34:42 with 63 villagers and 37 soldiers against 12 and 1. 16 archers, three militia and two skirmishers lost.

- The barracks at 6:58 instead of 8:44 and the third militia at 8:31 instead of 9:48: one second late.
- They killed one villager and one of them died by 12:00. So as many as were lost, which passes, but it's no success. At 10:29 they ran into six of his, and from then on they were on the run.
- **The price: the click at 9:35**, 109 seconds later than in match 1. The mark was 60 seconds later than opening 3's 7:17. The first four archers at 14:52 instead of 13:21.

**Changed:** back to four on wood once the barracks is placed, and during the click eight instead of eleven: there were 349 wood and 9 food at 10:00.

Two wins out of two, and both of them the archers'. If the next one isn't quicker, the drush costs more than it brings, and opening 3 is the better version of the same plan.

## Match 4: no gold, no knights (into a fast castle)

Map 2013, 20261217-224120, AI 9673a8f, ended at 26:13 as a loss, with 41 villagers and four soldiers against 48 and 17. The town centre was still working and nobody's AI gives up, so it was probably
ended by hand. It was going nowhere anyway.

- The third militia at 8:52, the click at 10:05, the Castle Age at 19:32, against 9:25 and 19:08 without a drush (experiment 63, match 5). The militia killed nobody.
- He came at 17:00 with skirmishers and spearmen and stayed. From 18:00 on nobody mined gold: 28 gold from 20:00 to the end, so one knight. **Against his skirmishers a knight was worth four to ten times its price**, says the
  threat matrix.
- 400 to 700 wood and some 30 food lay there meanwhile. 18 skirmishers came out one by one and died one by one.

**Changed:** off the gold in the Castle Age, she sells wood from 350 on; with less than 100 food and 250 wood, half the lumberjacks farm.

Still open: a first fighting force before the Castle Age when he's already at the door, and whether the drush does anything at all.
