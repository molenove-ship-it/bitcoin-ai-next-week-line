"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction for Bitcoin and AI agents in the
week ahead to /output/entry.txt. The line is a fixed, deterministic
string: no input, no network, no randomness. A built-in gate check
refuses to write an entry that would fail the competition gate
(UTF-8 text, 1-280 chars, not only whitespace, a single sentence).
"""

import os

ENTRY = (
    "Next week Bitcoin reclaims $55,000 after the AI agents that "
    "panic-dumped it below $50,000 on the NSA quantum warning form "
    "a DAO, vote to buy the dip, and immediately sue each other "
    "for insider trading."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_check(text):
    """Mirror of the competition gate: 1-280 UTF-8 chars, not blank."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry is %d characters, gate requires 1-280" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != encoded.decode("utf-8"):
        raise ValueError("entry is not valid UTF-8")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(ENTRY)))


if __name__ == "__main__":
    main()
