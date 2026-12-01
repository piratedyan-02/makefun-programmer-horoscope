#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope entry: writes one text to /output/entry.txt (gate: 1-159 UTF-8 chars)."""
import os

TEXT = 'Mercury enters your deploy pipeline today: expect a sudden outage, a blameless postmortem, and a promotion for the person who caused it.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 159, f"entry length {len(text)} outside gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
