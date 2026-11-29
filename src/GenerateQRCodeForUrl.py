"""Generate a JPEG QR code for an HTTP or HTTPS URL."""

import argparse
from pathlib import Path
from urllib.parse import urlsplit

import qrcode
from qrcode.exceptions import DataOverflowError


def generate_qr_code(url, output_path="assets/qrcode.jpg"):
    """Save a URL as a JPEG QR code and return its path."""
    url = url.strip()
    parsed = urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("Enter a complete URL starting with http:// or https://.")
    if any(character.isspace() for character in url):
        raise ValueError("The URL must not contain whitespace; encode spaces as %20.")

    output_path = Path(output_path).with_suffix(".jpg")
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    image = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path, format="JPEG", quality=100, subsampling=0)
    return output_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="?", help="URL to encode (prompts if omitted)")
    parser.add_argument(
        "-o", "--output", default="assets/qrcode.jpg",
        help="Output filename (default: assets/qrcode.jpg; extension becomes .jpg)",
    )
    args = parser.parse_args()
    try:
        url = args.url if args.url is not None else input("Enter URL: ")
        output_path = generate_qr_code(url, args.output)
    except DataOverflowError:
        parser.exit(1, "Error: This URL is too long to fit in a QR code.\n")
    except (ValueError, OSError, EOFError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"QR code saved to: {output_path.resolve()}")


if __name__ == "__main__":
    main()
