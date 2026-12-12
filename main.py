"""Write the houseplant's one-line note to the entry file."""

import os
from pathlib import Path

NOTE = (
    "You watered me on March 3 and promised 'every Sunday,' so I kept "
    "count the only way I can: seven dry leaves on the hallway rug. "
    "Please step around your calendar; the eighth is waiting its turn."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(NOTE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
