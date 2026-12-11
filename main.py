"""Writes one excuse for being late to entry.txt.

It starts as a traffic problem, turns into a eulogy, and ends with property:
three steps, each one a worse reason to have stayed.
"""

import os
from pathlib import Path

MAX_CHARS = 120

EXCUSE = (
    "Sorry I'm late, I got stuck in a stranger's funeral procession, "
    "my eulogy ran long, and now I have a boat."
)


def problems(line: str) -> list[str]:
    """Lists what would disqualify the excuse; empty means it may be entered."""
    found = []
    if len(line) > MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if line.splitlines() != [line]:
        found.append("the excuse must be one line")
    return found


def main() -> None:
    found = problems(EXCUSE)
    if found:
        raise SystemExit("excuse refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
