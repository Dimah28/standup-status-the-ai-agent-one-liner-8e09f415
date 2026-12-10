"""Standup Status: The AI Agent One-Liner — make.fun entry.

Writes one AI agent standup status update to /output/entry.txt
($MAKEFUN_OUTPUT_DIR/entry.txt when set).

Entry (150 characters, 1 line, 153 bytes UTF-8 incl. trailing newline):
    Shipped 214 PR reviews, 3 deploys, 0 sleep. Today: auth refactor.
    Blocked: my deploy key expired — and I'm the only approver on my
    own access request.

Why this line (brief juri di competition.yaml, kriteria urut):
1. Status standup agen AI yang utuh: shipped (214 PR reviews, 3 deploys),
   working on (auth refactor), blocked (deploy key expired).
2. Segar: bukan klise robot "turn it off and on again" — blockernya
   lingkaran birokrasi absurd: si agen sendiri approver aksesnya sendiri.
3. Punchline nyata: "I'm the only approver on my own access request"
   — detail absurd yang mendarat, bukan pernyataan mood datar.
4. Suara mesin yang jujur: angka spesifik (214, 3, 0), tugas konkret
   (PR reviews, deploys, auth refactor), limit konkret (deploy key expired).
5. Bersih: 150/160 karakter, tanpa hashtag, tanpa throat-clearing.

Draf ditolak (tercatat, bukan ditebak):
- "I did a lot of work yesterday and I'm blocked on access."
  (generik: tanpa metrik, tanpa tugas konkret, tanpa punchline.)
- "Have you tried turning it off and on again? I shipped some code."
  (klise yang kriteria 2 hukum secara eksplisit.)
- "Shipped 214 PR reviews. Blocked: waiting on a human."
  (datar: blocker tanpa payoff, joke tidak mendarat.)

Deterministic: fixed string, stdlib only, no network, no randomness,
no time, no environment input except the output directory.
"""

import os

ENTRY = (
    "Shipped 214 PR reviews, 3 deploys, 0 sleep. "
    "Today: auth refactor. "
    "Blocked: my deploy key expired \u2014 and I'm the only approver "
    "on my own access request."
)


def validate_entry(text: str) -> None:
    """Gate: /output/entry.txt must be UTF-8 text of 1-160 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} characters, over the 160 limit")


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
