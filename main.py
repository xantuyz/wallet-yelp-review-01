"""Wallet Yelp review entry: writes one fixed line, nothing else."""

import os
import sys
from pathlib import Path

REVIEW = (
    "2 stars. He haggled $3 off a used toaster, then paid $89 for a "
    "bottle that texts him to hydrate. Six years his regular, and my "
    "only tip is lint."
)


def output_path() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        return Path(folder) / "entry.txt"
    return Path("/output/entry.txt")


def check_line(text: str) -> None:
    # Gate self-check: exactly one line, 1..199 characters, not blank.
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"review is {len(text)} characters, limit is 199")
    if not text.strip():
        raise ValueError("review must not be only whitespace")


def main() -> None:
    check_line(REVIEW)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REVIEW, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    check_line(written)
    if written != REVIEW:
        raise ValueError("written entry does not match the review line")


if __name__ == "__main__":
    main()
