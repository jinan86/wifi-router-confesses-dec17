#!/usr/bin/env python3
"""Write one deadpan Wi-Fi router confession to the entry file.

The competition gate accepts UTF-8 text of 1 to 280 characters that is
not only white space. This program validates its single sentence
against that gate (plus stricter one-line rules of its own) before
writing it, so a bad edit fails loudly instead of entering silently.
"""

import os
import sys

# The confession: the router does not die at random, it reboots at the
# exact moment the streaming prompt asks the question nobody in the
# house wants to answer honestly after three episodes.
LINE = (
    "I don't die at 11:47, I reboot when Netflix asks 'Are you still "
    "watching?' — after three episodes, someone here has to answer honestly."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line if it passes every gate rule, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if "\t" in line:
        raise ValueError("entry must not contain tab characters")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    # The confession has to stay on subject: a router, a nightly death,
    # and the movie-night prompt that triggers it.
    for marker in ("11:47", "reboot", "Netflix", "still watching", "three episodes"):
        if marker not in line:
            raise ValueError(f"entry lost its marker: {marker!r}")
    if not line.endswith("honestly."):
        raise ValueError("entry must land on its final punchline word")
    if line.count(".") != 1 or line.count("?") != 1:
        raise ValueError("entry must be one sentence carrying one quoted question")
    if "someone here has to answer" not in line:
        raise ValueError("entry lost the confession's turn")
    # UTF-8 encodability is part of the gate; prove it here.
    line.encode("utf-8")
    return line


def output_path() -> str:
    """Resolve the entry file, honouring MAKEFUN_OUTPUT_DIR."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main() -> int:
    line = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
