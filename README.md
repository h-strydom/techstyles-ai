# Techstyles AI

Computer players for Age of Empires II: Definitive Edition. They should fight the way a decent human does: use a lead,
keep the army alive, look after the villagers, and not fall for the same trick twice.

| AI | Plays | State |
|---|---|---|
| **Artemis** | archers | being built: archer rush |
| **Athena** | infantry | being built: men-at-arms into archers |
| **Poseidon** | cavalry | being built: scout rush |
| **Zeus** | everything | the built-in AI as a starting point, being changed step by step |

Zeus starts from the AI that comes with the game, written by Promiskuitiv and owned by Microsoft. What's ours in it: everything after its first commit
(`git log ai/Zeus`). How it thinks: [docs/built-in-ai.md](docs/built-in-ai.md).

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
| `openings.per` | **what each opening wants, and when**: a table of numbers, one part per opening |
| `fighters.per` | how each kind of soldier attacks |
| `scout.per`, `camps.per` | finding our own sheep and boars; a good spot for the lumber camp |
| `economy.per`, `farms.per` | who gathers what, villagers, ages, boars, houses, camps, farms |
| `build.per` | the buildings, soldiers and technologies the opening asked for |
| `home.per` | defending against raids |
| `group.per` | soldiers leaving home together, as one group |
| `engage.per` | when to fight, whom to hit, when to pull back |
| `patrol.per` | looking for villagers when nobody is in sight |
| `safety.per` | getting out of the town centre's reach |
| `ids.per` | names for goals and for the game's own numbers |

Every AI can play every opening. Which one, and what else is worth tuning, is in its own folder:
**start in `ai/Artemis/constants.per`**.

Check your change before you start the game, which stops with an error box at any mistake:

```powershell
python tools\check.py
```

The commands are explained at <https://airef.github.io>.

What we build next, and what counts as done: [PLAN.md](PLAN.md).

## Does a change help?

Every claim about these AIs comes from a test in [experiments](experiments/README.md). Please test yours the same way: one
match says almost nothing, because the same map can end very differently twice.
