#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — a price-call ledger.

Fresh architecture: a price-call ledger. One row holds the direction,
the evidence, and the hedge; the assembler folds them into a single
call with no weasel words, and a gate enforces the 160-character cap
and the one-sentence shape. Pure stdlib, no network, no clock, no
randomness.
"""

import os
import sys

# (direction, evidence, hedge)
CALL = ("higher",
        "the dip buyers arrived before the dip did",
        "the sellers are still writing their apology tweets")

MAX_CHARS = 160


def assemble(call):
    direction, evidence, hedge = call
    return (
        f"Bitcoin closes {direction} tomorrow: {evidence}, "
        f"and {hedge}."
    )


def gate(text):
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate: call is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.count(".") != 1:
        raise SystemExit("gate: call must be exactly one sentence")
    if "Bitcoin" not in text or "tomorrow" not in text:
        raise SystemExit("gate: call must name Bitcoin and tomorrow")
    if "closes" not in text:
        raise SystemExit("gate: call must give a closing direction")


def main(argv):
    text = assemble(CALL)
    gate(text)
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return text


if __name__ == "__main__":
    main(sys.argv)
