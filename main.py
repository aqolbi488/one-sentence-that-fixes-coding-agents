#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt instruction for AI coding agents to
/output/entry.txt. The instruction targets the broken verification loop:
an agent declaring a task done without ever running the project's tests.

Deterministic: no network, no randomness, no environment dependence.
"""

import os

SENTENCE = (
    "Run the project's tests before calling a task done, "
    "and report which tests ran and what failed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
