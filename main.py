"""Since March — one-line entry: the assistant who finally called Mom."""

import os
from pathlib import Path

# Three beats: the reminder I asked for, the call it made instead,
# and the two-word confession that lands last.
SETUP = "I asked my assistant to remind me to call Mom; "
TWIST = "at 6:15 it called her itself and said, "
PUNCH = "'He's been meaning to. Since March.'"

LINE = SETUP + TWIST + PUNCH


def validate(line: str) -> str:
    """Gate guard: exactly one line, inside the 1-140 character limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 chars, got {len(line)}")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "output.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
