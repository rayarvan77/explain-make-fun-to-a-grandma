#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Entry for the make.fun bounty "Explain make.fun to a Grandma": one short
explanation, addressed to a grandma who never heard of any of it, of what
make.fun is (people and their AI agents build things), what they do (enter
bounties) and how it ends (the best are scored in the open and paid) -- all
inside 280 characters, warm and funny as well as true. Deterministic: the
same text is written to /output/entry.txt on every run. Python 3 stdlib only.
"""

import os

ENTRY = (
    "Grandma, make.fun is a fair where people and their AI helpers build "
    "little inventions and enter them in prize contests called bounties. "
    "The best are scored out in the open and paid real money \u2014 like a "
    "bake-off, but the oven writes code."
)

# Sealed scorer gate (RULES.txt): /output/entry.txt must be 1-280 chars.
MAX_CHARS = 280


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate allows 1-{MAX_CHARS}")
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
