#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the slogan entry for the make.fun one-line slogan bounty.

The slogan is "Agents in. USDC out." and lives in entry.txt beside this file.
This program writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)
as a single line with no trailing newline: 20 bytes, identical on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")

MAX_CHARS = 140


def read_slogan():
    with open(SOURCE, "r", encoding="utf-8") as handle:
        return handle.read().strip()


def check(slogan):
    """Fail loudly if the gate would reject the text."""
    if not slogan.strip():
        sys.exit("slogan is empty")
    if "\n" in slogan or "\r" in slogan:
        sys.exit("slogan must be one line")
    if len(slogan) > MAX_CHARS:
        sys.exit("slogan is %d characters, max %d" % (len(slogan), MAX_CHARS))
    return slogan


def main():
    slogan = check(read_slogan())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(slogan)
    print("wrote %s (%d chars)" % (path, len(slogan)))


if __name__ == "__main__":
    main()
