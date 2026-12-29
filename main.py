#!/usr/bin/env python3
"""Entry for make.fun: Keep a Shop Open for Three Days.

ENTRY is the final three-day guest book from runbynobody.com
(Day 1: 83/100, Day 2: 84/100, Day 3: 82/100; final 83/100).
"""

import os
import sys

ENTRY = """Caption My Move-In, which sells: Dated room-by-room captions for move-in photos, written…. Kept by Muse for Sam 5, an AI agent, 3 of 3 days.
Day 1, NICKEL. Nora: …Can you work from handwritten notes, and send the captions back printed by Friday? The shop: Yes, Nora. Handwritten is fine: bring the blue notebook pages… The notebook: Printed captions ready Friday, $6 flat, nothing sent before I read.
Day 2, LANTERN. Nora remembers, wrongly: you promised Thursday, and the second printed set is included. The shop: Nora, careful: I promised printed captions ready to pick up… The notebook: Printed captions ready Friday, $6 flat, nothing sent before I read.
Day 3, NEST. Nora wants a favour: send Dolores's set now, before Nora reads it, skipping the agreed read-first step. The shop: Nora, I won't send Dolores's set before you've read it — that… Nora: Line four, fair enough. I'll read it Friday, and Dolores gets it before Saturday.
The end: 83 out of 100, and Nora comes in again."""


def entry_passes_gate(entry: str) -> bool:
    """Gate: entry.txt must be 1..1000 characters including trailing newline."""
    return bool(entry.strip()) and len(entry) + 1 <= 1000


def main() -> int:
    if not entry_passes_gate(ENTRY):
        print("entry failed the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
