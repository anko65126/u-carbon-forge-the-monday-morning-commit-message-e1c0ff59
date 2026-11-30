#!/usr/bin/env python3
"""Emit one Monday-morning commit message to /output/entry.txt.

The script keeps exactly one job: print a single fixed sentence that
reads like a real commit message and leave the file byte-identical on
every run. The sentence runs 171 characters, inside the contest's
1-200 gate. Its humour comes from the chain of approvals that all
worked as designed while production still fell over at 09:04.
"""

import os

# One sentence, commit-message voice, first person implied by the log:
# staging passed, fourteen people approved, and the merge came from a
# laptop that has not been switched on since Friday.
COMMIT_LINE = (
    "fix: production broke at 09:04 because Friday's hotfix was tested "
    "on staging, approved in a 14-person meeting, and merged from a "
    "laptop that has not been switched on since"
)

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 200


def main() -> None:
    size = len(COMMIT_LINE)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(COMMIT_LINE)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != COMMIT_LINE:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
