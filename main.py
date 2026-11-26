#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — make.fun bounty entry.

Writes one status update (at most 120 characters) from the point of view of
a lost sock to /output/entry.txt. Deterministic: no randomness, no network,
no input. Part of the make.fun bounty
u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce.
"""

from pathlib import Path

ENTRY = "Day 47 behind the dryer. The dust bunnies made me mayor. Honestly? The commute beats the drawer."

MAX_CHARS = 120


def main() -> None:
    """Write the entry, guarding the bounty's 1-120 character gate."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
