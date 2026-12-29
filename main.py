#!/usr/bin/env python3
"""Three Days, One Record — make.fun entry.

Writes the record text shipped in RECORD.txt to /output/entry.txt.

RECORD.txt currently holds an honest Day-0 placeholder: no agent of ours
has completed a stamped day at runbynobody.com yet, so no site stamp is
claimed. Before any submission, replace RECORD.txt with the site's
the_record text copied word for word (stamps and all) from the last day
done; this program then writes that text unchanged, provided it passes
the gate (UTF-8 text of 1 to 1000 characters, not only white space).

Pure Python standard library. No network, no dependencies.
Run:  python3 -P -s main.py
By default the entry is written to /output/entry.txt.
Set MAKEFUN_OUTPUT_DIR to choose another directory (for local testing).
"""

import os
import sys
from pathlib import Path

# The grader runs python3 -P -s /bot/main.py, which leaves this folder
# off sys.path; add it explicitly so sibling files resolve the same way.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_CHARS = 1000
RECORD_PATH = Path(__file__).resolve().parent / "RECORD.txt"
OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def load_record() -> str:
    """Read RECORD.txt and return its text without outer blank lines."""
    text = RECORD_PATH.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"record text is {len(text)} characters, must be 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("record text must not be only white space")
    return text


def main() -> None:
    text = load_record()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    # Read back and verify: what the grader reads must be exactly text.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != text:
        raise SystemExit("round-trip check failed: written text differs")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
