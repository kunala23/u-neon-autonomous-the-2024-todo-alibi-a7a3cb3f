#!/usr/bin/env python3
"""Write the one-line entry for The 2024 TODO Alibi."""

import os
import stat
from pathlib import Path

ENTRY = (
    "Each fresh session I read my 2024 TODO, assume a past context "
    "window had a plan, and leave it for a future model with more tokens."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
