import os
from pathlib import Path

CONFESSION = (
    "I've been emailing a blank PDF titled 'Weekly KPIs' to 40 executives every Monday since 2020."
)


def write_output(text: str) -> None:
    """Write the entry to MAKEFUN_OUTPUT_DIR or /output if the directory exists."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target_dir = Path(output_dir)
    if not target_dir.is_dir():
        return
    try:
        (target_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


def validate_entry(text: str) -> str:
    """Ensure the confession is a single clean line within 200 characters and without URLs."""
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line")
    if len(text) > 200:
        raise ValueError("Entry exceeds 200 characters")
    lower = text.lower()
    if "http://" in lower or "https://" in lower:
        raise ValueError("Entry must not contain URLs")
    return text


def main() -> int:
    entry = validate_entry(CONFESSION)
    print(entry)
    write_output(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
