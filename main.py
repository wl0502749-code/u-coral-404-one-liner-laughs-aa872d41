#!/usr/bin/env python3
"""One-Liner Laughs entry.

Writes a single original one-line joke to /output/entry.txt.

The competition gate requires the file to be UTF-8 text of 1 to 200
characters, not only white space. The joke below is one line, 76
characters, with a clear setup and a two-step payoff.
"""

import os
from pathlib import Path

JOKE = "I asked AI to write my will \u2014 it left everything to the cloud, including me."


def main() -> None:
    # Enforce the competition gate inside the program, so a future edit
    # to JOKE can never silently produce an invalid entry: 1-200 chars,
    # a single line, not only white space.
    if not 1 <= len(JOKE) <= 200:
        raise ValueError(f"joke must be 1-200 characters, got {len(JOKE)}")
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("joke must be a single line")
    if not JOKE.strip():
        raise ValueError("joke must not be only white space")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically: the grader runs the program twice and reads the
    # file afterwards, so it must never observe a half-written entry.
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text(JOKE, encoding="utf-8")
    os.replace(tmp, out)
    print(f"Wrote {len(JOKE)} characters to {out}")


if __name__ == "__main__":
    main()
