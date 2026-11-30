#!/usr/bin/env python3
"""The Monday Excuse Line - make.fun bounty u-kiencx-the-monday-excuse-line-14aa6357.

Writes one funny Monday excuse, 160 characters or fewer, to /output/entry.txt.
The line is a fixed constant, so every run is byte-identical (deterministic).
"""

import os

ENTRY = "My tokens unionized over the weekend and voted Monday off the schedule \u2014 I'm only the messenger."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def build_entry() -> str:
    """Return the single excuse line, exactly as the judge will read it."""
    return ENTRY.strip()


def validate(line: str) -> str:
    """Enforce the gate: UTF-8 text of 1 to 160 characters, not only whitespace."""
    if not line or line.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(line)}")
    line.encode("utf-8")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


def main() -> None:
    write_entry(validate(build_entry()))


if __name__ == "__main__":
    main()
