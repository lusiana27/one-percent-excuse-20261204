#!/usr/bin/env python3
"""The One Percent Excuse — the laptop's one-line excuse for dying at 1%.

Writes exactly one line of text to /output/entry.txt (or to the directory
named by MAKEFUN_OUTPUT_DIR when the grader hands it over that way).
Standard library only; deterministic; no network, no input files.
"""

import os

LINE = "I didn't die at 1% from low battery, I died from your 47 tabs."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
