#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line, Real Laughs: Life With AI Assistants.

Writes one line to /output/entry.txt (or the path given as argv[1]).
Standard library only, fully deterministic: the same line every run.
"""

import os
import sys

# The field is crowded with apologies, bullet points, fridges and
# scheduled spontaneity, so this goes for a recognisable assistant moment
# nobody else is using — AI meeting notes solemnly processing a sneeze.
# Revision 1 cut the setup and made the deadline a specific Friday;
# revision 2 tightens further — "assigned" carries the owner, so the
# punchline lands clean on the Friday deadline.
ENTRY = (
    "I sneezed on a call; my AI assistant assigned 'achoo' three "
    "action items and a Friday deadline."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
