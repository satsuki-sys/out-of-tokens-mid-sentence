#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes one line: the error message an AI agent shows when it runs
out of tokens mid-sentence. Stdlib only.

v2 (revised from v1): the joke now lives in the error message's own
cost — the message itself spent the last tokens. Tighter, more
specific ("three tokens"), and the flat error tone turns into the
punchline instead of explaining it.
"""

import os

ENTRY = "Error: out of tokens. This message cost my last three tokens."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
