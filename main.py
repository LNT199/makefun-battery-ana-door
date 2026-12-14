#!/usr/bin/env python3
"""Write the battery's one-line verdict to the output file."""

import os
from pathlib import Path

ENTRY = "3%: you filmed forty strangers' fireworks, then asked me to text Ana 'outside' — she was already holding the door, watching you film."


def output_path() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = Path(raw)
    if raw.endswith(".txt"):
        return target
    return target / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
