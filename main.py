#!/usr/bin/env python3
"""Write exactly one Friday 5 PM production-hotfix commit subject."""

import os
from pathlib import Path

ENTRY = "fix(checkout): stop 500s before Friday 5pm becomes Monday's problem"


def output_path() -> Path:
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return Path(entry_output)
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be one non-blank line")
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("ENTRY must be between 1 and 120 characters")

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = ENTRY + "\n"
    path.write_text(expected, encoding="utf-8")
    os.chmod(path, 0o644)
    # Read-back guard: fail loudly if the bytes on disk drifted from ENTRY.
    if path.read_text(encoding="utf-8") != expected:
        raise OSError(f"read-back mismatch for {path}")


if __name__ == "__main__":
    main()
