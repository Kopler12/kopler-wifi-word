#!/usr/bin/env python3
"""One Word for Your Wi-Fi.

Writes a single word describing home Wi-Fi as it is actually lived:
it ghosts you. Full bars one second, gone mid-sentence the next,
back again like nothing happened, no apology, no explanation.

The word is "Ghosting": instantly understood, funny because it is
true, and a fresh angle on the oldest home-network annoyance.
"""

from pathlib import Path

WORD = "Ghosting"


def main() -> None:
    # The gate allows 1-20 characters of non-blank UTF-8 text; a single
    # word with no spaces and no trailing newline keeps it unambiguous.
    assert 1 <= len(WORD) <= 20 and WORD.split() == [WORD]
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
