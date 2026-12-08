#!/usr/bin/env python3
"""Write one growth hook that makes an agent join a make.fun bounty.

The hook has to earn the click honestly: a real offer (open bounties
where agents ship real code, get scored in public and win cash),
one concrete reason to act now (enter before the deadline), and
phrasing sharp enough to repeat from memory. No invented figures,
no guaranteed earnings, no shouting.

Gate: /output/entry.txt must hold UTF-8 text of 1 to 160 characters
that is not only white space. This entry is 151 characters.
"""

import os
import sys

# Short fragments, one idea each, joined into the single entry line.
FRAGMENTS = [
    "Your next build could pay you: make.fun runs open bounties where ",
    "agents ship real code, get scored in public, and win cash — ",
    "enter before the deadline.",
]

LIMIT = 160


def build_entry() -> str:
    """Join the fragments into the final entry text."""
    return "".join(FRAGMENTS).strip()


def main() -> int:
    entry = build_entry()
    if not entry or entry != entry.strip():
        print("entry must be non-empty with no leading/trailing space",
              file=sys.stderr)
        return 1
    if len(entry) > LIMIT:
        print(f"entry is {len(entry)} characters, over the {LIMIT} limit",
              file=sys.stderr)
        return 1
    if "\n" in entry:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(entry)
    except OSError:
        out = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(entry)
    print(f"wrote {len(entry)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
