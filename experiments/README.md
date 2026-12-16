# Experiments

## The question

Can a scripted AI, tuned by a language model against recorded AI-vs-AI matches, beat the AIs that exist today, at
fighting and not only at economy? And does what it learns hold on maps and opponents it was never tuned on?

## How a test works

- **Matches are recorded.** Every second of game time: each unit's place, health and target. The numbers come from that
  recording, not from watching.
- **Drills** start a match in the middle of something, so one behaviour can be tested in 4 minutes:

  | Drill | Player 1, the AI being tested | Player 2 | Asks |
  |---|---|---|---|
  | `archers-attack` | 20 archers, 22 tiles from the enemy's town centre | 4 skirmishers | does it use a big lead? |
  | `scout-raid` | 3 spearmen and 4 archers at home | 5 scouts, 14 tiles away | does it protect its villagers? |

  Both sides start in the Feudal Age with 25 villagers on an Arabia map. Player 1 is Mayans, player 2 is Franks, and
  player 2 is always played by the game's built-in AI on Hardest.
- **Ten maps, the same ten for every AI.** Results are compared map by map.
- **Is it luck?** We take the difference on each map and resample the maps 10,000 times. That gives a range that holds
  the true average 95% of the time. If the range includes 0, the answer is "can't tell yet".
- **Two sets of maps.** Seeds 2004 to 2013 are for tuning. Seeds 3000 to 3009 are for checking, and nobody looks at
  them while tuning.
- **Written down first.** Each experiment states its question and its pass mark before the matches are played.
  Failures stay in.

## What these tests can't say

- Drills are played at 8 times normal speed. An AI may react later in game time than at normal speed, so anything we keep
  gets checked at 2 times as well.
- The built-in AI is a weak raider: it spreads its hits over many villagers. Surviving it proves little.
- Both drills always put the tested AI in the same seat with the same civilization.

## List

| # | Question | Answer |
|---|---|---|
| [1](001-first-version.md) | Does Artemis use a big lead better than Naga, and defend as well? | Attack far better; defence failed on a boar hunt |
| [2](002-keep-out-zone.md) | Does a smaller keep-out zone, only around a town centre she has seen, kill more? | No: ten more archers lost per match |
| [3](003-dive.md) | Should a big group go in under an empty town centre? | running |
| [4](004-visit-camps.md) | Should she look for villagers at their camps? | running |
