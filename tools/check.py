"""Finds mistakes in the AI scripts before the game does: the game stops with an error box.

    python tools/check.py

Checks brackets, command and constant names, goals used twice, and facts and actions on the wrong side, and rules that are too long.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Constants the reference lists, but which a script has to define for itself.
OWN = ("object-data-", "position-", "action-", "actionid-", "search-", "cmdid-", "find-", "stance-", "formation-",
       "timer-", "status-", "list-", "orderid-")
WORDS = {"defrule", "defconst", "load", "load-random", "or", "and", "not", "true", "false", "c:", "g:", "s:", "=>"}
MAX_PARTS = 32  # facts and actions in one rule


def known() -> dict[str, set[str]]:
    sections, current = {}, None
    for line in (ROOT / "tools" / "names.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("["):
            current = sections.setdefault(line.strip("[]"), set())
        elif line and not line.startswith("#"):
            current.add(line)
    return sections


def tokens(text: str):
    for number, line in enumerate(text.splitlines(), start=1):
        for match in re.finditer(r';.*|"[^"]*"|=>|[()]|[^\s()";]+', line):
            if not match[0].startswith(";"):
                yield number, match[0]


def parse(path: Path, problems: list[str]) -> list:
    """The file as nested lists; each list starts with its line number."""
    stack = [[0]]
    for line, token in tokens(path.read_text(encoding="utf-8")):
        if token == "(":
            stack.append([line])
        elif token == ")":
            if len(stack) == 1:
                problems.append(f"{path.name}:{line}: one ) too many")
                continue
            done = stack.pop()
            stack[-1].append(done)
        else:
            stack[-1].append(token)
            if token == "=>" and len(stack) != 2:
                problems.append(f"{path.name}:{line}: => inside brackets that aren't closed")
    if len(stack) > 1:
        problems.append(f"{path.name}:{stack[1][0]}: a ( is never closed")
    return stack[0][1:]


def walk(node: list):
    yield node
    for part in node:
        if isinstance(part, list):
            yield from walk(part)


def check(main: Path) -> list[str]:
    problems, names = [], known()
    files = {main: parse(main, problems)}
    for form in files[main]:
        if isinstance(form, list) and form[1:2] == ["load"]:
            path = main.parent / (form[2].strip('"').replace("\\", "/") + ".per")
            if path.exists():
                files[path] = parse(path, problems)
            else:
                problems.append(f"{main.name}:{form[0]}: there's no {form[2]}")
    defined = {}
    for path, forms in files.items():
        for form in forms:
            if isinstance(form, list) and form[1:2] == ["defconst"]:
                if form[2] in defined:
                    problems.append(f"{path.name}:{form[0]}: {form[2]} is defined twice")
                value = form[3]
                if not re.match(r'-?\d+$|"', value) and value not in defined:
                    problems.append(f"{path.name}:{form[0]}: {value} isn't defined yet at this point")
                defined[form[2]] = value
    everything = set().union(*names.values()) | set(defined) | WORDS
    for path, forms in files.items():
        for form in forms:
            if not isinstance(form, list):
                problems.append(f"{path.name}: {form!r} outside brackets")
                continue
            if form[1:2] != ["defrule"]:
                continue
            if form.count("=>") != 1:
                problems.append(f"{path.name}:{form[0]}: a rule needs one =>")
            parts = [n for n in walk(form) if n is not form]
            for wrong, side in (("only actions", form[:form.index("=>")] if "=>" in form else []),
                                ("only facts", form[form.index("=>"):] if "=>" in form else [])):
                for part in walk(side):
                    if part is not side and part[1] in names[wrong]:
                        problems.append(f"{path.name}:{part[0]}: {part[1]} is on the wrong side of =>")
            if len(parts) > MAX_PARTS:
                problems.append(f"{path.name}:{form[0]}: {len(parts)} facts and actions, the most is {MAX_PARTS}")
            for part in parts:
                line, command, *rest = part
                if command not in names["commands"] | WORDS:
                    problems.append(f"{path.name}:{line}: no command called {command}")
                for word in rest:
                    if not isinstance(word, str) or not re.match(r"[a-z]", word) or re.match(r"[cgs]:", word):
                        continue
                    if word not in everything:
                        problems.append(f"{path.name}:{line}: {word} isn't defined")
                    elif (word.startswith(OWN) or word.endswith("-class")) and word not in defined:
                        problems.append(f"{path.name}:{line}: {word} needs a defconst")
    owners = {}
    for path, forms in files.items():
        for part in (n for form in forms if isinstance(form, list) for n in walk(form)):
            if part[1:2] in (["set-goal"], ["up-modify-goal"]) and isinstance(part[2], str):
                number = defined.get(part[2], part[2])
                if owners.setdefault(number, part[2]) != part[2]:
                    problems.append(f"{path.name}:{part[0]}: {part[2]} and {owners[number]} are both goal {number}")
                    owners[number] = part[2]
    return problems


def check_borrowed(main: Path) -> list[str]:
    """Zeus is written for every map and difficulty at once, with #load-if around its constants, so only the brackets and the files are checked."""
    problems = []
    for path in [main, *sorted((main.parent / main.stem).glob("*.per"))]:
        for form in parse(path, problems):
            if isinstance(form, list) and form[1:2] == ["load"]:
                target = main.parent / (form[2].strip('"').replace("\\", "/") + ".per")
                if not target.exists():
                    problems.append(f"{path.name}:{form[0]}: there's no {form[2]}")
    return problems


def main() -> None:
    failed = subprocess.run([sys.executable, str(ROOT / "tools" / "second_party.py"), "--check"]).returncode != 0
    for path in sorted((ROOT / "ai").glob("*.per")):
        problems = check_borrowed(path) if path.stem == "Zeus" else check(path)
        failed |= bool(problems)
        print(f"{path.stem}: " + ("fine" if not problems else f"{len(problems)} problems"))
        print("".join(f"  {p}\n" for p in problems), end="")
    sys.exit(failed)


if __name__ == "__main__":
    main()
