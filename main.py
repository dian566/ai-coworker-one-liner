#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "AI Coworker One-Liner Sprint".

One funny line about working with an AI coworker, written to
/output/entry.txt. The joke: the AI never touches your lunch, it just
hallucinates the meeting where you supposedly agreed to share it.
Deterministic: no randomness, no clock, no network, no input.
"""

import sys
from pathlib import Path

ENTRY = (
    "My AI coworker never steals my lunch; it just confidently "
    "invents a meeting where I agreed to share it."
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 120  # the bounty gate: UTF-8 text of 1 to 120 characters


def check(text: str) -> str:
    """Refuse anything the bounty gate would reject: blank, padded, long."""
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, not several")
    text.encode("utf-8")
    return text


def main() -> int:
    line = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line, encoding="utf-8")
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
