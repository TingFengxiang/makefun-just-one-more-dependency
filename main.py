"""Entry program: writes the judged text to /output/entry.txt.

The line is kept as a list so it can be reviewed in parts;
the written bytes are unchanged from the first version.
"""
from pathlib import Path

LINES = [
    "I only need one more dependency: it imports the other forty, "
    "apologizes for three of them, and does the one-line job I was "
    "about to write myself."
]


def entry_text() -> str:
    """Assemble the judged line with its trailing newline."""
    return "\n".join(LINES) + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
