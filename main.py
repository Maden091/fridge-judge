import os
from pathlib import Path

ENTRY = (
    "Family, it's 2:14 AM—on visit four, please either take the cheese slice "
    "or let me sleep."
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
    """Ensure the entry is a single clean line within 160 chars and without URLs."""
    if not text or text != text.strip():
        raise ValueError("Entry must be non-empty without leading/trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if len(text) > 160:
        raise ValueError("Entry must be at most 160 characters.")
    lower = text.lower()
    if "http://" in lower or "https://" in lower:
        raise ValueError("Entry must not contain URLs.")
    return text


def main() -> None:
    line = validate_entry(ENTRY)
    print(line)
    write_output(line)


if __name__ == "__main__":
    main()
