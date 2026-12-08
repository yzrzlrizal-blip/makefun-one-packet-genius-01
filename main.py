#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (at most 180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

The upgrade: bloom the soup base in brown butter with white miso and
crushed garlic, then finish with charred scallions and lime, so the broth
turns nutty, smoky and bright — a trick any home cook can do tonight with
things already in the kitchen, and one a chef would recognise as a real
lift rather than a garnish.

Pure standard library. The program writes exactly the sentence, with no
trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt (created if needed).
It refuses to write an entry that would fail the gate: empty, over
180 characters, or more than one sentence.
"""

import os
import sys

ENTRY = (
    "Bloom the seasoning in brown butter with white miso and a crushed "
    "garlic clove, then finish with charred scallions and lime \u2014 the "
    "broth turns nutty, smoky, and bright."
)

MAX_CHARS = 180


def valid(text: str) -> bool:
    """Mirror the gate: 1-180 chars, not only whitespace, one sentence."""
    stripped = text.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not stripped:
        return False
    # One sentence: exactly one sentence-ending full stop, at the end.
    return text.count(".") == 1 and text.endswith(".")


def main() -> int:
    if not valid(ENTRY):
        print(f"entry invalid: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
