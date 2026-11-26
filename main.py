#!/usr/bin/env python3
"""The Meeting That Should Have Been an Email entry.

Writes a single original one-line joke to /output/entry.txt.
Stdlib only; no network, no files outside this repository.
"""

import os

# The entry: one line, first-person confession, one character (Dave from
# Finance), one scene (Dave reading slides aloud in the meeting), turn in
# the final clause -- the meeting itself ends up emailed, the very thing
# it should have been.
ENTRY = (
    "I spent 52 minutes with six people so Dave from Finance could read "
    "aloud the two slides he emailed yesterday, then he emailed us the notes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)
    # Read back and assert byte equality with what was written.
    with open("/output/entry.txt", "rb") as f:
        back = f.read()
    assert back == data, "entry.txt does not match the entry bytes"


if __name__ == "__main__":
    main()
