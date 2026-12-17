# How the built-in AI decides

The game ships its own AI as plain text, in the folder `resources/_common/ai/Promisory`: 38 files, 119,000 lines. This is what it does on Hardest, in our words, none of its code. Read on 2026-12-17; a patch of the game can
change it. **Checked** means the rule was looked up twice, **read** means once, and **guess** is a conclusion nobody has tested.

## One number runs its army (checked)

It subtracts our military population from its own, and turns that into a level. It knows the size of our army without scouting (guess: the kinds of unit it has to see).

| In the Feudal Age | Level |
|---|---|
| 12 or more ahead | 2 |
| 6 to 11 ahead | 1 |
| 5 ahead to 3 behind | 0 |
| 4 to 10 behind | -1 |
| 11 to 18 behind | -2 |
| 19 or more behind | -3 |

From the Castle Age on the steps are wider: 7 and 15 ahead, 7, 15 and 23 behind (read). **It counts heads.** A skirmisher counts as much as a knight, and upgrades don't count.

- **Attack in the Feudal Age:** at level 2, or at level 1 when we have fewer than two towers, or with four against one at most (checked). With knights already at level 0 with 11 soldiers (read).
- **Retreat:** at level -1 (read). Also from a single mangonel it sees, while it has no siege of its own and at most two knights (checked), from 10 to 12 spearmen or six to seven camels when it has knights (read), and from castle fire
  without rams (checked).
- **Who retreats doesn't fight back for twelve seconds** (checked). It sets all its soldiers to no attack itself, which is the mistake we had ([experiment 67](../experiments/067-hitting-back.md)).

## What it trains (read)

| It sees | It makes up to |
|---|---|
| 3, 5, 7, 10, 15 riders | 4, 8, 12, 16, 24 spearmen |
| 3, 5, 7, 10, 15 archers | 6, 10, 14, 20, 30 skirmishers |
| 4 or more riders, not scouts, when it plays knights itself | as many camels, 20 at most |
| 10 archers and skirmishers, or siege | two mangonels |

On open land maps it nearly always opens with an archery range. That's the spearmen and skirmishers of every match so far.

## Economy (read)

- The Feudal Age as soon as it can be paid, at 20 to 22 villagers. The Castle and Imperial Age as well, the resources are set aside for them. Up to three town centres in the Castle Age, and a fourth later.
- Dead gold miners: one new camp near gold, then none for five minutes (checked). Nothing found that calls a gold pile dangerous, so its villagers go back to the same one.
- It calls itself under attack with five of us in its town, when it's also behind. Its villagers stop fighting back against four archers, three infantry or four riders.

## What Hardest doesn't get

Extreme has scripted unit control that Hardest lacks: dodging mangonels, mangonels that aim ahead, scouts that hunt villagers, villagers who go into the town centre, repairs of castles (read). Hardest gets no extra resources: those rules
are switched off in this edition (checked).

## Giving up (read)

Not before 10 to 14 minutes, and not with 66 people or more. Against another AI only when it's as good as dead: no villagers and no town centre, or under 30 people against 75. So our wins have to be played out.

## How to abuse it (guesses, each one a test)

1. Show one mangonel to its Feudal army, and hunt it down during the twelve seconds.
2. Stay four heads ahead in the Feudal Age, seven in the Castle Age, with the cheapest soldiers there are. Then it never attacks.
3. Show it five riders, and come with archers.
4. Four archers at its gold: too few for the alarm, too many for its villagers. Then come back to the same gold.

## How to round its edges (if we improve a copy)

| Edge | Fix | Test |
|---|---|---|
| Counts heads | count what an army is worth ([threats.md](threats.md)) | 10 knights against 14 skirmishers: does it attack? |
| Stops fighting when it retreats | defensive stance, and only retreat where there's somewhere to go | soldiers lost per retreat |
| Runs from one mangonel | run up to it with seven or more per mangonel, unless it's being repaired | abuse 1 |
| Miners return to their death | a pile where two died is closed for some minutes, another one is used | abuse 4 |
| Unit control only on Extreme | switch it on | a copy with it against one without |
