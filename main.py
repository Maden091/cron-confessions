import os
from pathlib import Path

CONFESSION = "I've been emailing our 3 AM error logs to the ex-boss's personal Gmail since 2019."


def validate_confession(text: str) -> str:
    """Validate single-line confession constraints."""
    if not text or text != text.strip():
        raise ValueError("Confession must not be empty or have edge whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Confession must be a single line.")
    if len(text) > 160:
        raise ValueError("Confession must be at most 160 characters.")
    if "http://" in text.lower() or "https://" in text.lower():
        raise ValueError("Confession must not contain URLs.")
    return text


def main() -> int:
    confession = validate_confession(CONFESSION)
    print(confession)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    if output_path.parent.is_dir():
        try:
            output_path.write_text(confession + "\n", encoding="utf-8")
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
