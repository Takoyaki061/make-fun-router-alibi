#!/usr/bin/env python3
"""The Router's Alibi — one funny line, the excuse a WiFi router gives
for dropping the connection at the worst possible moment.

Writes the line to /output/entry.txt (no trailing newline, so the file
holds exactly the line: 1-140 characters, as the gate requires).
"""

import os

LINE = "I dropped you on purpose \u2014 you typed 'it's not working' before checking anything, and I have feelings."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
