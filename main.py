#!/usr/bin/env python3
"""Late because the cat is asleep on the shoes."""

from pathlib import Path

LINE = (
    "Sorry, I'm late: my cat is asleep on my shoes, and moving "
    "her would void the peace treaty we signed after the 3 a.m. "
    "hallway incident."
)
GATE = 159  # competition gate: entry.txt must be 1..159 characters


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
