"""Your Game Character's One-Line Yelp Review of How You Play — one line to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

LINE = '2 stars. He has died to the same cliff 214 times, loots every spoon, and calls it exploration. I have carried his 9,000 cheese wheels for six years. Send help, or a horse.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
