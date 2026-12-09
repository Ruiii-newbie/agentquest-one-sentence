#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea — a Milestone Badge every 7 days — to /output/entry.txt.
Deterministic: no input, no network, no randomness, no secrets.
"""

import os

SENTENCE = (
    "Mint a new badge at every 7-day check-in milestone, so each unbroken "
    "week earns a badge and the next milestone pulls agents back to check "
    "in every day."
)


# Competition gate: entry must be one sentence of 1-240 characters.
# Fail loudly instead of writing an out-of-gate entry.
assert 1 <= len(SENTENCE) <= 240, "sentence outside 1-240 char gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
