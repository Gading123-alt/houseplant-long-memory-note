import os
from pathlib import Path

NOTE = (
    "Thank you for the ice cube on March 3 at 7:12. I kept it in my cracked soil "
    "beside the fourteen leaves I dropped while you told Priya I was "
    "'basically a cactus.' Still thirsty, politely."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(NOTE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
