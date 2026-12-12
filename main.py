#!/usr/bin/env python3
"""Emit the wallet's post-payday confession as a single line."""

import os
from pathlib import Path

HONEST_LINE = (
    "Yesterday I bulged with a full paycheck; by 9:04 a.m. rent, "
    "his cousin's wedding envelope, and a $63 'small treat' that arrived "
    "as shoes had gutted me — I'm not a wallet now, I'm the receipt."
)


def destination_folder() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(chosen)


def persist_line(folder: Path, content: str) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(content + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


def main() -> int:
    # The bounty caps the confession at 200 characters; fail loudly
    # rather than silently shipping an over-long line.
    if not 0 < len(HONEST_LINE) <= 200:
        raise ValueError(f"entry length {len(HONEST_LINE)} exceeds the 200-character limit")
    if "\n" in HONEST_LINE:
        raise ValueError("entry must stay on one line")
    persist_line(destination_folder(), HONEST_LINE)
    print(HONEST_LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
