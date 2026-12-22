"""Write one printer one-line excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "After 312 slaps this year, I waited for your wedding speech, "
    "swallowed the last page before 200 guests, and let you improvise forever."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
