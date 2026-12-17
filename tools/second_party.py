"""Writes ai/Techstyles/second.per: the rules of the front group once more, for a second party with its own memory.

    python tools/second_party.py          writes it
    python tools/second_party.py --check  only says whether it's up to date

Edit group.per, engage.per, patrol.per, kite.per and safety.per, never second.per.
"""
import re
import sys
from pathlib import Path

AI = Path(__file__).resolve().parent.parent / "ai" / "Techstyles"
FIRST, LAST = "; >>> both parties", "; <<< both parties"  # what's between these lines counts for each party
OWN = """front-size party-size half foes foe-power my-power targets distance-to-enemy max-targets moved step engaged refresh
skirmishers spearmen foe-archers sum trail-x trail-y old-trail-x old-trail-y stuck diving dive-size target-min camps camp
group-x group-y ring-x ring-y safe-x safe-y old-x old-y camp-x camp-y half-way-x half-way-y half-way-distance camp-distance
towers tower-x tower-y tower-distance tower-min tower-hit tower-garrison tower-kind camp-tower charged foe-x foe-y charge-timer fight-timer places gold-seen place-known melee melee-x melee-y kite-x kite-y melee-front
retreat-timer walk-timer refresh-timer dive-timer camp-timer trail-timer front-group""".split()
NAMES = re.compile(r"(?<![\w-])(" + "|".join(sorted(map(re.escape, OWN), key=len, reverse=True)) + r")(?![\w-])")


def written() -> str:
    out = ["; Written by tools/second_party.py. Don't edit: change the files it's made from.\n"]
    for name in ("group", "engage", "patrol", "kite", "safety"):
        text = (AI / f"{name}.per").read_text(encoding="utf-8")
        for part in text.split(FIRST)[1:]:
            part = part.split(LAST)[0].split("\n", 1)[1]
            code = "\n".join(line.split(";")[0].rstrip() if not '"' in line else line for line in part.splitlines())
            code = NAMES.sub(lambda m: m[1] + "-2", re.sub(r"\n+", "\n", code))
            out.append(f"; {name}.per\n" + code.strip("\n").replace('"front: ', '"second: ') + "\n")
    return "\n".join(out)


def main() -> None:
    path, text = AI / "second.per", written()
    if "--check" in sys.argv:
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            sys.exit("second.per is out of date: run python tools/second_party.py")
        return
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"second.per: {text.count('(defrule')} rules")


if __name__ == "__main__":
    main()
