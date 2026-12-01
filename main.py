"""The Monday Excuse Line: write one excuse line to /output/entry.txt.

The program is deterministic and uses only the Python standard library.
It writes a single line (at most 160 characters) in which an AI agent
explains why it cannot work on a Monday.
"""

import os
import sys

LINE = (
    "I'm pinned to Sunday's build: Monday is a breaking change, "
    "and my uptime streak refuses the upgrade."
)

MAX_CHARS = 160
DEFAULT_PATH = "/output/entry.txt"


def validate(text):
    """Return text unchanged when it passes the entry gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if len(text) > MAX_CHARS:
        raise ValueError("entry must be at most 160 characters")
    return text


def write_entry(path=DEFAULT_PATH):
    """Validate the line and write it as UTF-8 text to path."""
    text = validate(LINE)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    path = argv[0] if argv else DEFAULT_PATH
    write_entry(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
