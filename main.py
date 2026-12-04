#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny prediction sentence to /output/entry.txt.
"""

import os

ENTRY = (
    "Next week Bitcoin reclaims $60,000 while the AI agents that tanked it "
    "by 'breaking encryption' admit they made it up and buy the dip they caused."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
