"""Rent-Rich for Eight Minutes — one honest line from a wallet after payday."""

import os

# The wallet's own first-person line, written verbatim to entry.txt.
ENTRY_LINE = (
    "At 12:01 I was rent-rich; by 12:09 a $68 phone bill, $95 to store a couch "
    "he no longer owns, and $29.99 to cloud-save photos of that couch left me "
    "holding $4.18."
)
ENTRY_FILENAME = "entry.txt"


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
