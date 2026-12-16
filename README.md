# Techstyles AI

Computer players for Age of Empires II: Definitive Edition. They should fight the way a decent human does: use a lead,
keep the army alive, look after the villagers, and not fall for the same trick twice.

| AI | Plays | State |
|---|---|---|
| **Artemis** | archers | first version: one opening (archer rush) |
| **Athena** | infantry | not started |
| **Poseidon** | cavalry | not started |

## Install

```powershell
.\install.ps1
```

This copies the AIs into the game's own AI folder. Start the game and pick one for any computer player. Run it again
after every change.

## Change them

Each AI is a `.per` file in `ai/` plus a folder of the same name:

| File | What's in it |
|---|---|
| `constants.per` | **Start here.** The numbers worth tuning are at the top, with what they do |
| `setup.per` | runs once, at the start |
| `sense.per` | the time, the enemy, where the town centres are |
| `economy.per` | who gathers what, buildings, training, technologies |
| `home.per` | defending against raids |
| `front.per` | the attacking group |

Check your change before you start the game, which stops with an error box at any mistake:

```powershell
python tools\check.py
```

The commands are explained at <https://airef.github.io>.

## Does a change help?

Every claim about these AIs comes from a test in [experiments](experiments/README.md). Please test yours the same way: one
match says almost nothing, because the same map can end very differently twice.
