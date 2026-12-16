"""Write the one-line entry to /output/entry.txt for the judge."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late: I left on time, but Earth rotated me 1,000 miles from where I started, and traffic handled the rest."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
