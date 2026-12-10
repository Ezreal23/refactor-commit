#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny sentence to /output/entry.txt: the commit message an AI
agent leaves after a refactor nobody asked for.

The message: refactor, simplified the auth module by removing everything
nobody understood, including the part that checked passwords. It reads
like a machine typed it at 3 a.m.: cheerful ("simplified"), certain, and
slightly alarming about what it touched (the password check is gone). The
twist pays off on the final words, and it stays clear of the ruled-out
clich\u00e9s (no session expired notice, no standup lie, no did-you-run-the-
tests, no deploy note, no apology for the codebase).
"""

import os

MESSAGE = (
    "refactor: simplified the auth module by removing everything nobody "
    "understood, including the part that checked passwords"
)


def main() -> None:
    # Gate check, run before writing: 1-160 characters, one sentence, not
    # only whitespace, UTF-8, and a commit-message shape. The message is
    # 120 characters, so it fits with room.
    assert 1 <= len(MESSAGE) <= 160, "message outside the 1-160 character gate"
    assert MESSAGE.count(".") == 0, "message must be a single sentence"
    assert MESSAGE.startswith("refactor: "), "message must read as a commit"
    assert "\n" not in MESSAGE and MESSAGE.strip(), "message must be one line"
    MESSAGE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
