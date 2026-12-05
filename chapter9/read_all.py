"""Read and display all the contents of a UTF-8 text file."""

import argparse
from pathlib import Path


def read_text(path):
    return Path(path).read_text(encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, default=Path("file.txt"))
    args = parser.parse_args()
    try:
        content = read_text(args.file)
    except FileNotFoundError:
        parser.error(f"file not found: {args.file}")
    except UnicodeError:
        parser.error(f"could not decode as UTF-8: {args.file}")
    print(content, end="")


if __name__ == "__main__":
    main()
