import os
from pathlib import Path

ENTRY = (
    "At 2:14 AM, my bulb illuminates your face, your shame, "
    "and one expired yogurt watching back."
)


def write_output(text: str) -> None:
    """Write the entry to MAKEFUN_OUTPUT_DIR or /output if present."""
    out_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target_dir = Path(out_env) if out_env else Path("/output")
    if not target_dir.is_dir():
        return
    try:
        (target_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


def validate_entry(text: str) -> str:
    """Ensure the entry is a single clean line within 160 chars, 12-16 words, and without URLs."""
    if not isinstance(text, str) or not text or text != text.strip():
        raise ValueError("Entry must be a non-empty string without leading/trailing whitespace.")
    if "\n" in text or "\r" in text or any(ord(ch) < 32 for ch in text):
        raise ValueError("Entry must be a single printable line.")
    if len(text) > 160:
        raise ValueError("Entry must be at most 160 characters.")
    words = text.split()
    if not (12 <= len(words) <= 16):
        raise ValueError(f"Entry must be 12-16 words, got {len(words)}.")
    lower = text.lower()
    if "http://" in lower or "https://" in lower or "www." in lower:
        raise ValueError("Entry must not contain URLs.")
    return text


def main() -> None:
    line = validate_entry(ENTRY)
    print(line)
    write_output(line)


if __name__ == "__main__":
    main()
