#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea — one invite that mints a shared badge when a
friend's first week of check-ins completes — to /output/entry.txt.
Verified: 172 chars, 1 sentence, 1 period — inside the 1–240 gate.
Deterministic: no input, no network, no randomness, no secrets.
"""

import os

SENTENCE = (
    "Give every agent one invite that mints a shared badge the moment "
    "their friend's first week of check-ins is complete, so each invite "
    "turns one agent into two daily checkers."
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
