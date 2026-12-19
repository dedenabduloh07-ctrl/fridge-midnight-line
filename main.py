"""Fridge at Midnight entry (standard library only).

One sentence (160 chars, cap 280) about opening the fridge at midnight:
a tiny press conference, avoiding the stock sad-light / snack-raid /
diet-vow angles. Written to /output/entry.txt.
"""
import os

LINE = (
    "At midnight I open the fridge not because I'm hungry, but to hold a "
    "tiny press conference where the leftovers decline to comment and the "
    "cheese takes questions."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
