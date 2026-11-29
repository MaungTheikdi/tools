"""Compress a JPEG, PNG, or WebP image."""

import argparse
from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = PROJECT_ROOT / "assets" / "before_compress"
DEFAULT_OUTPUT = PROJECT_ROOT / "assets" / "after_compress"
SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def compress_image(input_path, output_path=None, quality=80):
    """Save a compressed copy and return its path."""
    input_path = Path(input_path)
    if not 1 <= quality <= 95:
        raise ValueError("Quality must be between 1 and 95.")
    if output_path is None:
        output_path = input_path.with_name(f"{input_path.stem}_compressed{input_path.suffix}")
    output_path = Path(output_path)
    formats = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG", ".webp": "WEBP"}
    image_format = formats.get(output_path.suffix.lower())
    if image_format is None:
        raise ValueError("Output must have a .jpg, .jpeg, .png, or .webp extension.")
    if input_path.resolve() == output_path.resolve():
        raise ValueError("Output must be different from the input file.")
    with Image.open(input_path) as image:
        image = ImageOps.exif_transpose(image)
        if image_format == "JPEG" and image.mode not in ("RGB", "L"):
            image = image.convert("RGB")
        options = {"optimize": True}
        if image_format in ("JPEG", "WEBP"):
            options["quality"] = quality
        output_path.parent.mkdir(parents=True, exist_ok=True)
        image.save(output_path, format=image_format, **options)
    return output_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT), help="Input image or directory (default: assets/before_compress)")
    parser.add_argument("-o", "--output", help="Output file or directory (default for directories: assets/after_compress)")
    parser.add_argument("-q", "--quality", type=int, default=80, help="JPEG/WebP quality, 1-95 (default: 80)")
    args = parser.parse_args()
    source = Path(args.input)
    if not 1 <= args.quality <= 95:
        parser.error("Quality must be between 1 and 95.")
    if source.is_dir():
        destination = Path(args.output) if args.output else DEFAULT_OUTPUT
        if source.resolve() == destination.resolve():
            parser.error("Input and output directories must be different.")
        images = sorted(p for p in source.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS)
        if not images:
            print(f"No supported images found in: {source.resolve()}")
            return
        failures = 0
        for image in images:
            try:
                output = compress_image(image, destination / image.name, args.quality)
                print(f"Saved: {output.resolve()} ({image.stat().st_size:,} -> {output.stat().st_size:,} bytes)")
            except (ValueError, OSError) as error:
                failures += 1
                print(f"Error processing {image.name}: {error}")
        if failures:
            parser.exit(1, f"Failed to process {failures} image(s).\n")
        return
    try:
        output = compress_image(args.input, args.output, args.quality)
        original_size = Path(args.input).stat().st_size
        output_size = output.stat().st_size
    except (ValueError, OSError, UnidentifiedImageError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"Saved: {output.resolve()} ({original_size:,} -> {output_size:,} bytes)")


if __name__ == "__main__":
    main()
