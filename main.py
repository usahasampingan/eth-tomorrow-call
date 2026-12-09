"""ETH Tomorrow entry: writes the sharpest one-sentence price call to /output/entry.txt."""

import os

ENTRY = (
    "ETH falls tomorrow: the Dec 9 FOMC holds rates and signals no January "
    "cut, crushing rate-cut hopes and extending ETH's 13% weekly slide from "
    "$1,430, with momentum sellers in control. "
    "Dead on a daily close above $1,470."
)

if not 1 <= len(ENTRY) <= 240:
    raise ValueError(f"entry must be 1-240 characters, got {len(ENTRY)}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
