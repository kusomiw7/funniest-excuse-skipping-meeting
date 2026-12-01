#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one line -- the funniest excuse for skipping a meeting -- to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``), as the bounty
requires. The line is fixed: no randomness, no clock, no network, so
every run produces byte-identical output.

Entry (118 characters):
    I have to skip the meeting -- my houseplant just filed for
    emancipation, and I need to be home for the custody hearing.
"""

import os

LINE = (
    "I have to skip the meeting \u2014 my houseplant just filed for "
    "emancipation, and I need to be home for the custody hearing."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, and the line
    # is judged exactly as written.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)  # readable by every user, as the grader collects it
    print(LINE)


if __name__ == "__main__":
    main()
