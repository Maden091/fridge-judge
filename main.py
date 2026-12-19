import os
from pathlib import Path

LINE = "Family group chat: someone is on visit four at 2 AM, eating shredded cheese standing up."


def validate_line(text: str) -> str:
    """Validate that the entry line meets length, format, and URL constraints."""
    if "\n" in text or "\r" in text:
        raise ValueError("Line must be a single line")
    if len(text) > 160:
        raise ValueError(f"Line too long: {len(text)} > 160")
    words = text.split()
    if not (12 <= len(words) <= 16):
        raise ValueError(f"Word count out of range: {len(words)} not in 12..16")
    lower = text.lower()
    if "http://" in lower or "https://" in lower or "www." in lower:
        raise ValueError("Line must not contain a URL")
    return text


def main() -> None:
    line = validate_line(LINE)
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    elif Path("/output").is_dir():
        out_path = Path("/output") / "entry.txt"
    else:
        return
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
