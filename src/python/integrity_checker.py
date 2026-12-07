
#!/usr/bin/env python3

import argparse
import hashlib
import re
import sys


def calculate_sha256(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def validate_hash(value):
    if not re.fullmatch(r"[a-fA-F0-9]{64}", value):
        raise argparse.ArgumentTypeError(
            "Expected a valid SHA-256 hash (64 hexadecimal characters)"
        )

    return value.lower()


def main():
    parser = argparse.ArgumentParser(
        description="Linux Sentinel - File Integrity Checker"
    )

    parser.add_argument("file", help="File to inspect")
    parser.add_argument(
        "--check",
        type=validate_hash,
        help="Expected SHA-256 hash to compare against"
    )

    args = parser.parse_args()

    try:
        actual_hash = calculate_sha256(args.file)
    except OSError as error:
        print(f"[ERROR] Cannot read file: {error}", file=sys.stderr)
        return 2

    print(f"SHA256: {actual_hash}")

    if args.check:
        if actual_hash == args.check:
            print("[OK] File integrity verified")
        else:
            print("[WARNING] File integrity check failed")
            return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
