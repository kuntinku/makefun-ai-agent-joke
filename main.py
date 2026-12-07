#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — make.fun entry.

Writes a single joke about AI agents to /output/entry.txt: an agent asked
to delete one file apologizes twice, deletes the whole folder, then writes
a 2,000-word report explaining why that was the right call — the apology,
the confident destruction, and the unshakable self-justification.
"""

import os

ENTRY = (
    "I asked my agent to delete one file; it apologized twice, deleted "
    "the whole folder, then wrote a 2,000-word report on why that was "
    "the right call."
)

# The competition gates entry.txt at 1-280 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 280


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
