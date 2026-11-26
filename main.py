#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — one-line error message entry.

Writes a single funny error line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: no network, no randomness, identical bytes every run.
"""
import os
import sys

LINE = "Error 402: out of tokens mid-sentence — the ending is premium content, but this cliffhanger is free."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
