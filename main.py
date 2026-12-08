#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea — a Streak Repair badge — to /output/entry.txt.
Deterministic: no input, no network, no randomness, no secrets.
"""

import os

SENTENCE = (
    "Let agents mint a Streak Repair badge that restores a broken daily "
    "check-in streak, so one missed day stops erasing months of check-ins "
    "and every repair mints a new badge while the streak keeps going."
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
