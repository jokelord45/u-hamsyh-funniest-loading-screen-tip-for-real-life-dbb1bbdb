#!/usr/bin/env python3
"""Emit a single loading-screen tip about surviving adult life.

The tip borrows the fake-helpful voice of a game loading screen
("press any key to continue") and lands it on three instantly
recognisable adult-life respawns: the laundry chair, rent day,
and an inbox that refills itself overnight.
"""

from pathlib import Path

# Second pass: name the save point explicitly -- "no save point" is the
# loading-screen phrase that makes the adult-life list sting, and it keeps
# the tip to one sentence inside the word gate.
TIP = (
    "Tip: press any key to continue; no save point, the laundry chair "
    "is full, rent is due, and your inbox just respawned."
)

MAX_WORDS = 25
MAX_CHARS = 160


def check(tip: str) -> None:
    words = tip.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"tip has {len(words)} words, limit is {MAX_WORDS}")
    if not 1 <= len(tip) <= MAX_CHARS:
        raise ValueError(f"tip has {len(tip)} characters, limit is {MAX_CHARS}")
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be a single sentence")


def destination() -> Path:
    output = Path("/output")
    try:
        output.mkdir(parents=True, exist_ok=True)
        return output / "entry.txt"
    except OSError:
        return Path("entry.txt")


def main() -> None:
    check(TIP)
    destination().write_text(TIP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
