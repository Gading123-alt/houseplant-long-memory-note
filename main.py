import os
import stat

NOTE = (
    "Lovely of you to water the basil at 7:12 and tell it 'grow big for me'; "
    "I've moved my last green leaf toward Mrs. Chen's window, where the soil "
    "is still dark and somebody says good morning at dawn."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(NOTE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
