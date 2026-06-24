import argparse
import os

def xor_bytes(data: bytes, key: bytes) -> bytes:
    klen = len(key)
    return bytes([b ^ key[i % klen] for i, b in enumerate(data)])

def convert_to_dat(input_path: str, output_path: str, key: bytes, header_size: int = 4096):
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input not found: {input_path}")

    with open(input_path, "rb") as fin, open(output_path, "wb") as fout:
        header = fin.read(header_size)
        if not header:
            raise ValueError("Empty or too small file.")

        obf_header = xor_bytes(header, key)

        # write obfuscated header
        fout.write(obf_header)

        # copy rest (no encryption)
        while True:
            chunk = fin.read(1024 * 1024)
            if not chunk:
                break
            fout.write(chunk)

    print(f"[OK] Wrote: {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert MP4 to DAT with XOR header obfuscation")
    parser.add_argument("input", help="Input .mp4 file")
    parser.add_argument("output", help="Output .dat file")
    parser.add_argument("--key", default="ktv-secret", help="XOR key string")
    parser.add_argument("--header", type=int, default=4096, help="Header size in bytes (default 4096)")

    args = parser.parse_args()

    key_bytes = args.key.encode("utf-8")
    # Convert to DAT file from download dir. mahninsi.mp4 out dir is also download dir. with mahninsi.dat

    # How to use
    """
    python convert_to_dat.py song.mp4 song1.dat --key mykey123 --header 4096
    python src/convert_to_dat.py downloads/mahninsi.mp4 downloads/mahninsi.dat
    python convert_to_dat.py "input.mp4" "output.dat" --key "ktv-secret" --header 4096
    """
    convert_to_dat(args.input, args.output, key_bytes, args.header)