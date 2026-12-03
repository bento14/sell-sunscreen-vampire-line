#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire.

The entry program for the vampire sunscreen contest. It joins the two
halves of the sales line, checks the result against the 199-character
cap and that it actually pitches sunscreen to a vampire, and saves it
as entry.txt under MAKEFUN_OUTPUT_DIR (/output by default).

The pitch itself: one coat of SPF 5000, zero smoke, then the thing
the vampire really wants, brunch in daylight with no cape to explain.
The closer turns the sun from enemy into a friend who misses you.
"""

from pathlib import Path
import os

SALES_BITS = (
    "SPF 5000: one coat, zero smoke, and you can finally do brunch "
    "in daylight without explaining the cape.",
    "The sun called \u2014 it misses you.",
)

CHAR_LIMIT = 199


def assemble_pitch():
    return " ".join(SALES_BITS)


def guard_pitch(line):
    if not line.strip():
        raise ValueError("pitch came out empty")
    if len(line) > CHAR_LIMIT:
        raise ValueError(
            "pitch is %d chars, past the %d cap" % (len(line), CHAR_LIMIT)
        )
    if "SPF" not in line:
        raise ValueError("pitch never names the sunscreen")
    if "cape" not in line:
        raise ValueError("pitch never names the vampire")


def main():
    line = assemble_pitch()
    guard_pitch(line)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
