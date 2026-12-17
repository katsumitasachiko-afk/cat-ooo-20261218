#!/usr/bin/env python3
"""Cat's Out of Office - writes the contest entry to entry.txt.

The output directory is taken from MAKEFUN_OUTPUT_DIR, falling back to /output.
The entry is one single line: the out-of-office auto-reply a cat sets up while
its owner is away on vacation.
"""

import hashlib
import os
from pathlib import Path

GATE_MAX = 200
TARGET_MIN = 150
TARGET_MAX = 196
WORD_MIN = 26
WORD_MAX = 38

# Final entry: 186 chars on the line, 187 including the trailing newline, 31 words.
ENTRY = (
    "Out of office: my human is on vacation. I am auditioning her "
    "replacements; three shortlisted, references checked. The tall one "
    "passed the lap trial. His toothbrush is already in our cup."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry source must be one line"
    text = ENTRY + "\n"

    # Hard gate: 1-200 characters, one line only.
    assert 1 <= len(text) <= GATE_MAX, (
        f"char count {len(text)} outside 1-{GATE_MAX} gate"
    )
    assert text.count("\n") == 1 and text.endswith("\n"), "entry must be one line"
    words = len(text.split())
    assert WORD_MIN <= words <= WORD_MAX, (
        f"word count {words} outside {WORD_MIN}-{WORD_MAX}"
    )
    # Target band from the brief: 150-196 chars incl newline (0.75-0.98x gate).
    assert TARGET_MIN <= len(text) <= TARGET_MAX, (
        f"char count {len(text)} outside {TARGET_MIN}-{TARGET_MAX} target band"
    )

    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {path}")
    print(f"entry={ENTRY}")
    print(f"words={words} chars_line={len(ENTRY)} chars_incl_newline={len(text)}")
    print(f"sha256={digest}")


if __name__ == "__main__":
    main()
