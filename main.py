#!/usr/bin/env python3
"""Entry for Two Hours Late, One Perfect Excuse (<25 words).

One tow explains both the two hours and the silence: the phone
was inside the car.
"""
import os

ENTRY = "Boss, I'm two hours late because my car got towed with my phone inside it. I just got both back and I'm en route."
LIMIT = 180
MAX_WORDS = 24  # brief: under 25 words


def main():
    assert 1 <= len(ENTRY) <= LIMIT
    assert len(ENTRY.split()) <= MAX_WORDS
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
