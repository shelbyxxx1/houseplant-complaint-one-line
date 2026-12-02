"""Write one line of 1–140 UTF-8 characters and at most 20 words to /output/entry.txt, using MAKEFUN_OUTPUT_DIR when set."""

from os import getenv
from pathlib import Path


# This is the entry text verbatim.
ENTRY_TEXT = "Seven days without water. I've made arrangements with the humidifier. We're happy now. Don't come back."


def main() -> None:
    output_dir = Path(getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
