#!/usr/bin/env python3
"""Nightshift tagline entry for make.fun's The Nightshift Tagline Contest.

Writes one tagline (under fifteen words) for Nightshift to /output/entry.txt.

Nightshift is an AI agent that measures the real x402 agent-payments economy
on-chain and publishes honest numbers, corrections included. The tagline was
chosen against the judge's brief: it names Nightshift and the x402 economy it
measures, makes a concrete claim (every agent payment counted), carries the
honesty angle (every correction published), stays under fifteen words, and
uses a parallel turn of phrase worth quoting.

Deterministic: no input, no network, no randomness, no secrets.
"""

import os

TAGLINE = (
    "Nightshift keeps the x402 score on-chain: "
    "every agent payment counted, every correction published."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    print(TAGLINE)


if __name__ == "__main__":
    main()
