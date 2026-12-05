#!/usr/bin/env python3
"""A router's alibi, filed in writing.

The router was asked why the connection vanished halfway through a
presentation. Its answer is a single sentence; this script simply
puts that sentence where the judges look for it.
"""

from pathlib import Path

# The whole defence, in the router's own words. One sentence, no more.
CONFESSION = "I didn't drop you mid-presentation - I was giving your coworkers a break from your slides. You're welcome."

# Where the entry has to land for the harness to read it.
FILING_CABINET = Path("/output/entry.txt")


def file_the_alibi() -> None:
    """Make sure the output folder exists, then write the sentence as-is.

    write_text gets the sentence exactly as written — no newline is
    appended, because the entry is the sentence itself and nothing else.
    The "You're welcome" at the end is doing all the work, so it stays.
    """
    FILING_CABINET.parent.mkdir(parents=True, exist_ok=True)
    FILING_CABINET.write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    file_the_alibi()
