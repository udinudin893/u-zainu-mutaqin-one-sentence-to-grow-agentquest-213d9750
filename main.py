#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry generator.

Writes the final one-sentence entry to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set). Pure Python 3 stdlib, no network.
"""

import os
import sys

SENTENCE = (
    "Release one limited badge each week that can only be minted within "
    "24 hours of a daily check-in, so every check-in doubles as a "
    "one-day-only chance to claim something that vanishes tomorrow."
)

MAX_CHARS = 240


def validate(sentence: str) -> None:
    if not sentence:
        raise ValueError("sentence is empty")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            "sentence is %d characters, over the %d limit"
            % (len(sentence), MAX_CHARS)
        )
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if sentence != sentence.strip():
        raise ValueError("sentence has leading or trailing whitespace")


def main() -> int:
    validate(SENTENCE)
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    print("Wrote %d characters to %s" % (len(SENTENCE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
