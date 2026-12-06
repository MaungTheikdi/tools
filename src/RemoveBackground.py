"""Remove image backgrounds and save transparent PNG files."""

import argparse
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = PROJECT_ROOT / "assets" / "before_remove_background"
DEFAULT_OUTPUT = PROJECT_ROOT / "assets" / "after_remove_background"
SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def remove_background(source, destination, session):
    """Remove a background without overwriting an existing file."""
    from rembg import remove

    source, destination = Path(source), Path(destination)
    if destination.suffix.lower() != ".png":
        raise ValueError("Output must have a .png extension to preserve transparency.")
    if source.resolve() == destination.resolve():
        raise ValueError("Output must be different from the input file.")
    data = source.read_bytes()
    result = remove(data, session=session)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("xb") as output:
        output.write(result)
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=DEFAULT_INPUT,
                        help="Input image or directory (default: assets/before_remove_background)")
    parser.add_argument("-o", "--output", type=Path,
                        help="Output PNG file or directory (default for directories: assets/after_remove_background)")
    args = parser.parse_args()
    source = args.input
    if not source.exists():
        parser.error(f"Input does not exist: {source}")
    if source.is_dir():
        destination = args.output or DEFAULT_OUTPUT
        if source.resolve() == destination.resolve():
            parser.error("Input and output directories must be different.")
        images = sorted(p for p in source.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS)
        if not images:
            print(f"No supported images found in: {source.resolve()}")
            return
        jobs = [(image, destination / (image.stem + ".png")) for image in images]
    elif source.is_file():
        jobs = [(source, args.output or source.with_name(source.stem + "_no_background.png"))]
    else:
        parser.error(f"Input is not a file or directory: {source}")

    try:
        from rembg import new_session
        session = new_session()
    except ImportError:
        parser.exit(1, "Install dependencies with: pip install -r requirements-background.txt\n")
    except Exception as error:
        parser.exit(1, f"Could not initialize background removal: {error}\n")
    failures = 0
    for image, output in jobs:
        try:
            remove_background(image, output, session)
            print(f"Saved: {output.resolve()}")
        except Exception as error:
            failures += 1
            print(f"Error processing {image.name}: {error}")
    if failures:
        parser.exit(1, f"Failed to process {failures} image(s).\n")


if __name__ == "__main__":
    main()
