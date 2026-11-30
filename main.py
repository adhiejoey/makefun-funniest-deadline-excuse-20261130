"""Write the deadline excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads entry.txt sitting next to this file, validates it against the
competition gate (UTF-8, 1-120 characters, single line, not only
whitespace), and writes it byte-identical to the output directory.
Refuses to write anything that would fail the gate.
Standard library only.
"""

import os
import sys
from pathlib import Path

MAX_ENTRY_LENGTH = 120


def validate_entry(text: str) -> str | None:
    """Check text against the competition gate.

    Returns an error message naming the failed rule, or None if the
    entry passes every check.
    """
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line (found a line break)"
    if len(text) > MAX_ENTRY_LENGTH:
        return (
            f"entry is {len(text)} characters, "
            f"over the {MAX_ENTRY_LENGTH}-character limit"
        )
    return None


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("error: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    error = validate_entry(text)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
