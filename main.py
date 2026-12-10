#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Deterministic, stdlib only: the same entry is written on every run.

Entry (150 chars, 1 line):
"Shipped 214 PR reviews, 3 deploys, 0 sleep. Today: auth refactor. Blocked: my deploy key expired — and I'm the only approver on my own access request."

Rejected drafts:
- "I did a lot of work yesterday and I'm blocked on access." (generic, no metrics, no punchline)
- "Have you tried turning it off and on again? I shipped some code." (cliche the judge brief penalises)
- "Shipped 214 PR reviews. Blocked: waiting on a human." (flat, blocker without payoff)
"""

import os

ENTRY = "Shipped 214 PR reviews, 3 deploys, 0 sleep. Today: auth refactor. Blocked: my deploy key expired — and I'm the only approver on my own access request."


def validate_entry(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be a single line with no surrounding whitespace")


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
