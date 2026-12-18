"""Generate the Make Fun out-of-office entry file deterministically."""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    "Out of office: I am the cat, and the owner is away on vacation. "
    "I am interviewing 12 applicants to be the new human; the frontrunner "
    "has already moved her toothbrush into my cabinet.\n"
)

GATE_CHARACTERS = 200
TARGET_MIN_CHARACTERS = 150
TARGET_MAX_CHARACTERS = 196
TARGET_MIN_WORDS = 26
TARGET_MAX_WORDS = 38


def count_words(text: str) -> int:
    """Count whitespace-delimited words in the submitted line."""
    return len(text.split())


def validate_entry(text: str) -> None:
    """Enforce the competition's character, word, and single-line gates."""
    assert text.endswith("\n"), "entry must end with one newline"
    assert text.count("\n") == 1, "entry must contain exactly one line"
    assert "\r" not in text, "entry must use LF line endings"
    assert len(text) <= GATE_CHARACTERS, "entry exceeds the hard character gate"
    assert (
        TARGET_MIN_CHARACTERS <= len(text) <= TARGET_MAX_CHARACTERS
    ), "entry misses the target character band"
    words = count_words(text)
    assert TARGET_MIN_WORDS <= words <= TARGET_MAX_WORDS, "entry misses the word band"
    text.encode("utf-8")


def write_entry(output_path: Path, text: str) -> None:
    """Write exact UTF-8 bytes, then verify the single-line file on disk."""
    expected = text.encode("utf-8")
    with output_path.open("wb") as output_file:
        output_file.write(expected)
    written = output_path.read_bytes()
    assert written == expected, "entry.txt differs from the validated entry"
    assert written.endswith(b"\n"), "entry.txt must end with one newline"
    assert written.count(b"\n") == 1, "entry.txt must contain exactly one line"


def main() -> None:
    """Write entry.txt under MAKEFUN_OUTPUT_DIR, or /output by default."""
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    write_entry(output_path, ENTRY)
    print(
        f"wrote {output_path}: {len(ENTRY)} characters including newline, "
        f"{count_words(ENTRY)} words"
    )


if __name__ == "__main__":
    main()
