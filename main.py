#!/usr/bin/env python3
"""2 AM fridge excuse entry: publish the line as entry.txt."""
import os
from pathlib import Path

TEXT = "The snacks filed for witness protection; I am legally forbidden to reveal their location."


def main() -> int:
    assert len(TEXT.split()) < 15
    out = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
