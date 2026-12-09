#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — one line of comedy about Wi-Fi passwords.

Writes exactly one line to /output/entry.txt (UTF-8, 1-140 chars).
Python stdlib only; no network, no input files, no secrets.
"""

import os

LINE = "The guest Wi-Fi password is 'PleaseLeave' \u2014 the router sets boundaries better than I do."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
