"""Fridge at Midnight entry (standard library only).

One sentence (160 chars, cap 280) about opening the fridge at midnight:
a tiny press conference, avoiding the stock sad-light / snack-raid /
diet-vow angles. Written to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "At midnight I open the fridge not because I'm hungry, but to hold a "
    "tiny press conference where the leftovers decline to comment and the "
    "cheese takes questions."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
