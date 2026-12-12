"""Your Session Has Expired: the one-line version that hurts.

Writes one line of plain text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). The line is the notice itself:
the session expired, and "Save draft" was decorative all along.
"""

import os

LINE = "Your session has expired. Please log in again to discover that 'Save draft' was decorative all along."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
