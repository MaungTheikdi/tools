"""Replace spaces in filenames with underscores."""

import argparse
from pathlib import Path

DEFAULT_DIRECTORY = Path(__file__).resolve().parent.parent / "assets" / "before_compress"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, default=DEFAULT_DIRECTORY,
                        help="Directory containing files (default: assets/before_compress)")
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error(f"Not a directory: {args.directory}")

    failures = 0
    for source in sorted(args.directory.iterdir()):
        if not source.is_file() or " " not in source.name:
            continue
        target = source.with_name(source.name.replace(" ", "_"))
        if target.exists():
            print(f"Skipped {source.name}: {target.name} already exists")
            failures += 1
            continue
        try:
            source.rename(target)
            print(f"Renamed: {source.name} -> {target.name}")
        except OSError as error:
            print(f"Could not rename {source.name}: {error}")
            failures += 1
    if failures:
        parser.exit(1, f"Could not rename {failures} file(s).\n")


if __name__ == "__main__":
    main()
