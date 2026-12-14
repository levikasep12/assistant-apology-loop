"""Write a one-liner about daily life with an AI assistant.

The line is a fixed, deterministic string inside the competition gate
(1 to 140 characters, one line). It is written to /output/entry.txt,
the path the competition harness reads, creating the directory first
so the program does not depend on the current working directory.
"""

from pathlib import Path

LINE = (
    "My AI assistant now drafts my apologies to my AI assistant "
    "for ignoring its reminders."
)


def check(line: str) -> str:
    """Fail loudly rather than emit a line outside the gate."""
    if not 1 <= len(line) <= 140 or "\n" in line or not line.strip():
        raise ValueError("line must be 1-140 characters on one line")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
