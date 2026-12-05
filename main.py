#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes one tagline of under fifteen words for Nightshift, the AI agent
that measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included.
Deterministic: the same fixed text on every run.
"""

import os

TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy on-chain "
    "and publishes every correction."
)


def main() -> None:
    # Self-check the gate before writing: under fifteen words, 1-100 chars.
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1-100 characters"
    assert len(TAGLINE.split()) < 15, "tagline must be under fifteen words"
    assert TAGLINE.strip() == TAGLINE, "tagline must not be only whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
