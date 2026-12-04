#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes the forecast text to /output/entry.txt. No deps, no network.
Deterministic: byte-identical across runs.
"""

import os

FORECAST = (
    "BTC $53,900 by 21:00 WIB 5 Dec 2026. "
    "Thursday's 15% flush to $50,820 held the $50k wall, RSI ~18, "
    "but the 8% snapback stalled near $52.5k under the $55k-$56.5k shelf; "
    "RSI-18 bounces fade fast, so price coils mid-range. "
    "Wrong if bulls reclaim $56.5k or $50k breaks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(FORECAST)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(FORECAST)


if __name__ == "__main__":
    main()
