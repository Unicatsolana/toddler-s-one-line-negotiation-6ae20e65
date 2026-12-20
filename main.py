"""Write the one-line entry for Toddler's One-Line Negotiation."""

import os

LINE = "I can't eat that potato now, a pea touched it and made it pea-flavored."


def validate(line: str) -> str:
    """Return line only if it is truly one line within the length gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line without newline characters")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(line) <= 120 or not line.strip():
        raise ValueError("entry must be 1-120 non-whitespace characters")
    return line


def main() -> None:
    line = validate(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        written = handle.write(line)
    if written != len(line):
        raise OSError(f"short write: {written} of {len(line)} characters")


if __name__ == "__main__":
    main()
