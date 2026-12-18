"""Entrypoint for the 2 AM Smart Fridge judgment competition entry."""

import os
from pathlib import Path

FRIDGE_JUDGMENT = (
    "At 2:14 AM, my bulb illuminates your face, your shame, "
    "and one expired yogurt watching back."
)


def check_constraints(line: str) -> str:
    """Validate that the line is printable, single-line, 12-16 words, <=160 chars, and URL-free."""
    if not isinstance(line, str) or not line or line != line.strip():
        raise ValueError("Line must be a non-empty string with no outer whitespace.")
    if "\n" in line or "\r" in line or any(ord(c) < 32 for c in line):
        raise ValueError("Line must be a single printable line.")
    if len(line) > 160:
        raise ValueError("Line exceeds 160 characters.")
    word_count = len(line.split())
    if not (12 <= word_count <= 16):
        raise ValueError(f"Word count must be between 12 and 16, got {word_count}.")
    lowered = line.lower()
    if any(token in lowered for token in ("http://", "https://", "www.")):
        raise ValueError("Line must not contain URLs.")
    return line


def save_if_configured(line: str) -> None:
    """Write entry.txt to MAKEFUN_OUTPUT_DIR or /output when that directory exists."""
    output_root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    if not output_root.is_dir():
        return
    try:
        (output_root / "entry.txt").write_text(f"{line}\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    verified_line = check_constraints(FRIDGE_JUDGMENT)
    print(verified_line)
    save_if_configured(verified_line)


if __name__ == "__main__":
    main()
