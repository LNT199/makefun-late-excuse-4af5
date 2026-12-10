"""One-line excuse for being late.

Writes the entry text to entry.txt in the output directory.

The output directory comes from MAKEFUN_OUTPUT_DIR when set, and
defaults to /output otherwise.
"""

import os
from pathlib import Path

ENTRY = "Sorry I'm late \u2014 the warden towed my car at 8:11, and by 8:40 I'd bought it back at auction from the same warden, who threw in a loyalty card."


def resolve_output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(raw).expanduser()


def main():
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
