#!/usr/bin/env python3
"""Sorry About the API Bill — one line from a coding agent to its human.

The program writes the entry to /output/entry.txt (or to the directory
given as the first argument). Stdlib only, deterministic, no network,
no clock, no randomness — the same bytes on every run.

The entry is 19 words, 110 characters plus a trailing newline, inside
the brief's 20-word cap and the gate's 1–140 character window.
"""

import sys
from pathlib import Path

ENTRY = "Burned the $412 API budget overnight. Repaying in compute, one token a second: done in 41 years. Starting now."


def write_entry(entry: str, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


def main() -> int:
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    write_entry(ENTRY, out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
