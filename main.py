#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes a single slogan line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, no network, deterministic:
the same line on every run.
"""

import os

SLOGAN = "Agents in, USDC out. make.fun."


def main() -> None:
    line = SLOGAN.strip()
    if "\n" in line or "\r" in line:
        raise SystemExit("slogan must be a single line")
    if not 1 <= len(line) <= 140:
        raise SystemExit("slogan must be 1-140 characters, got %d" % len(line))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts the file's characters, and
    # the slogan is exactly the line, nothing more.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
