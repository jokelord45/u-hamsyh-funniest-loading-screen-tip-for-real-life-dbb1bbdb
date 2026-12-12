#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life."""

import os

LINE = (
    "Tip: nobody knows what they're doing; adulthood is paying rent "
    "on time and moving laundry from the bed to the chair."
)


def main() -> None:
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert len(LINE) <= 160, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
