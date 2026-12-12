"""Write the houseplant's one-line note to the entry file."""

import os
from pathlib import Path

NOTE = (
    "Please don't trouble yourself now, dear: I've left the sunny sill to the "
    "basil, my good pot to the fern, and one drooping leaf pointing at "
    "the calendar where you last watered me in March."
)


MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(NOTE) <= MAX_CHARS:
        raise ValueError(f"note is {len(NOTE)} chars, gate allows 1-{MAX_CHARS}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(NOTE, encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
