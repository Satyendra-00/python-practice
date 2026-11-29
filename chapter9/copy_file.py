"""Copy a file to a second path without changing its bytes."""

import argparse
from pathlib import Path


def copy_file(source, destination):
    """Copy source to destination, rejecting paths to the same file."""
    source = Path(source)
    destination = Path(destination)
    if source.resolve() == destination.resolve() or (
        destination.exists() and source.samefile(destination)
    ):
        raise ValueError("source and destination must be different files")
    destination.write_bytes(source.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=Path("file.txt"))
    parser.add_argument(
        "destination", nargs="?", type=Path, default=Path("file_copy.txt")
    )
    args = parser.parse_args()
    try:
        copy_file(args.source, args.destination)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"Contents copied from {args.source} to {args.destination}.")


if __name__ == "__main__":
    main()
