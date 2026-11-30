#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — entry program.

Writes exactly one complaint line, in a dog's voice, to /output/entry.txt.
Deterministic: no input, no network, no randomness, no clock. The line is a
fixed constant chosen by scoring candidates against the published judge
criteria in RULES.txt (see BUILD.md).
"""

import os
import stat

LINE = (
    "He leaves for 'five minutes' and comes back smelling like another dog, "
    "and I'm supposed to act surprised."
)


def main() -> None:
    # Gate self-check (mirrors the sealed scorer in RULES.txt): the entry
    # must be UTF-8 text of 1 to 140 characters, not only white space, and a
    # single line. Refuse to write anything that fails it.
    if not (1 <= len(LINE) <= 140):
        raise SystemExit("entry line outside the 1-140 character gate")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if not LINE.strip():
        raise SystemExit("entry line must not be only white space")
    LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.umask(0o022)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
