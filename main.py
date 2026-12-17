"""Cron Job Confessions: A 140-Character One-Line Excuse."""

from pathlib import Path

LINE = "I fired every five minutes instead of every five hours because I lost my reading glasses."


def validate_line(line: str) -> None:
    """Validate that the confession is a single line, <= 140 chars, and has no links or control chars."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("Confession must be a single non-empty line.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("Confession must not contain tabs or control characters.")
    if len(line) > 140:
        raise ValueError(f"Confession exceeds 140 characters ({len(line)}).")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Confession must not contain URLs or links.")


def main() -> None:
    """Validate and print the confession, and write /output/entry.txt if /output exists."""
    validate_line(LINE)
    print(LINE)
    output_dir = Path("/output")
    if output_dir.is_dir():
        try:
            (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
