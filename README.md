# Techstyles AI

Computer players for Age of Empires II: Definitive Edition. They should fight the way a decent human does: use a lead,
keep the army alive, look after the villagers, and not fall for the same trick twice.

| AI | Plays | State |
|---|---|---|
| **Artemis** | archers | first version: one opening (archer rush) |
| **Athena** | infantry | not started |
| **Poseidon** | cavalry | first version: one opening (scout rush), made to test the others' defence |

## Install

```powershell
.\install.ps1
```

This copies the AIs into the game's own AI folder. Start the game and pick one for any computer player. Run it again
after every change.

## Change them

Every AI stands on the same base. Defending, fighting and looking after the army are done once, well, in
`ai/Techstyles/`, and a fix there helps them all:

| `ai/Techstyles/` | What's in it |
|---|---|
| `setup.per` | runs once, at the start |
| `sense.per` | the time, the enemy, where the town centres are |
| `economy.per`, `farms.per` | who gathers what, villagers, ages, houses, camps, farms |
| `home.per` | defending against raids |
| `group.per` | soldiers leaving home together, as one group |
| `engage.per` | when to fight, whom to hit, when to pull back |
| `patrol.per` | looking for villagers when nobody is in sight |
| `safety.per` | getting out of the town centre's reach |
| `ids.per` | names for goals and for the game's own numbers |

What makes Artemis Artemis is in her own folder, and so on for the others:

| `ai/Artemis/` | What's in it |
|---|---|
| `constants.per` | **Start here.** The settings worth tuning, with what they do |
| `buildings.per` | her military buildings |
| `army.per` | what she trains and researches |

Check your change before you start the game, which stops with an error box at any mistake:

```powershell
python tools\check.py
```

The commands are explained at <https://airef.github.io>.

What we build next, and what counts as done: [PLAN.md](PLAN.md).

## Does a change help?

Every claim about these AIs comes from a test in [experiments](experiments/README.md). Please test yours the same way: one
match says almost nothing, because the same map can end very differently twice.
