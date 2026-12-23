#!/usr/bin/env python3
"""Write one dying-phone joke for the make.fun 3% battery contest.

The grader runs this file with no network and no input. It writes a
single English sentence to ``entry.txt`` inside the output directory
named by ``MAKEFUN_OUTPUT_DIR`` (``/output`` when the variable is
unset). The sentence is fixed, so every run produces identical bytes.
"""

import os
import sys
from pathlib import Path

# The gate for this bounty: UTF-8 text, 1 to 140 characters, and not
# only white space. The joke itself is one sentence spoken by a phone
# whose battery has just hit 3 percent.
MIN_CHARS = 1
MAX_CHARS = 140
ENTRY_NAME = "entry.txt"


def last_words() -> str:
    """Return the phone's one line, assembled from its two beats.

    Beat one is the specific, recognisable behaviour: the owner is
    still draining a nearly dead phone by sharing its hotspot with a
    laptop. Beat two is the twist the sentence lands on.
    """
    setup = "I'm at 3% and you're still sharing my hotspot with your laptop"
    punchline = "so congratulations on scheduling a double funeral."
    return f"{setup}, {punchline}"


def check_gate(text: str) -> None:
    """Raise ValueError unless *text* passes this bounty's gate."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text[-1] not in ".!?":
        raise ValueError("entry must end as one finished sentence")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    # The line is plain ASCII, which is valid UTF-8 by construction;
    # encode once here so a future edit cannot smuggle in bytes the
    # gate would reject.
    text.encode("utf-8")


def output_directory() -> Path:
    """Where the grader expects the entry, per the harness contract."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(directory: Path, text: str) -> Path:
    """Write *text* as entry.txt inside *directory*; return the path."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / ENTRY_NAME
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main() -> int:
    line = last_words()
    check_gate(line)
    written = write_entry(output_directory(), line)
    print(f"wrote {len(line)} characters to {written}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
