#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt instruction for AI coding agents to
/output/entry.txt. The instruction targets the broken verification loop:
an agent declaring a task done without ever running the project's tests.

Deterministic: no network, no randomness, no environment dependence.
"""

import os
import sys


def validate_sentence(sentence: str) -> None:
    """Refuse to write an entry that breaks the 1-200 char one-sentence gate.

    The bounty requires a single sentence of 1-200 characters. A blank or
    overlong sentence would fail the gate, so fail loudly here instead of
    writing an invalid entry.
    """
    if not sentence.strip():
        print("error: entry sentence must not be blank", file=sys.stderr)
        sys.exit(1)
    if len(sentence) > 200:
        print(
            f"error: entry sentence is {len(sentence)} chars, "
            "over the 200-char limit",
            file=sys.stderr,
        )
        sys.exit(1)

SENTENCE = (
    "Run the project's tests before calling a task done, "
    "and report which tests ran and what failed."
)


def main() -> None:
    validate_sentence(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
