#!/usr/bin/env python3
"""Write the AI Shorts formula entry (gate: 1-280 characters)."""
import os

ENTRY = (
    "0-2s:06:00 alarm,wallet↑'Slept;AI farmed,one broke'(loop:bal?) "
    "Wordcaps Inter900/64@62% white/black,yellow#/verb,red risk."
    "2-7 02 claim,7-12 03:30 swap,12-17 05 quest,17 rehook'failed',"
    "17-24 why,24-28 bal,28-30 tmrw?↺⏰."
    "Runway9:16,ElevenLabs1.05x,CapCut,cut2.5s.Series:locks stay."
)
assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def main() -> None:
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            break
        except OSError:
            continue
    print(ENTRY)
    print(f"[{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
