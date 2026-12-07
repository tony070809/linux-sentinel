
#!/usr/bin/env python3

import os
import stat
import argparse


def check_permissions(path):
    try:
        file_stat = os.stat(path)
        permissions = stat.S_IMODE(file_stat.st_mode)

        if permissions & stat.S_IWOTH:
            print(f"[WARNING] World-writable: {path}")

    except PermissionError:
        print(f"[SKIPPED] Permission denied: {path}")

    except OSError as error:
        print(f"[ERROR] {path}: {error}")


def audit_directory(directory):
    for root, dirs, files in os.walk(directory):
        for name in dirs + files:
            path = os.path.join(root, name)
            check_permissions(path)


def main():
    parser = argparse.ArgumentParser(
        description="Linux file permission auditor"
    )

    parser.add_argument("directory", help="Directory to audit")
    args = parser.parse_args()

    if not os.path.isdir(args.directory):
        parser.error("The specified path is not a directory")

    audit_directory(args.directory)


if __name__ == "__main__":
    main()

