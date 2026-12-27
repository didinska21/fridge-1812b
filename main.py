#!/usr/bin/env python3
"""Write the fridge-1812b entry to /output/entry.txt."""

from pathlib import Path

LINE = "You call Kevin 'leftover rice,' but after nine days on my second shelf he's grown a grey sweater — eat him, bury him, or charge him rent."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
