"""Write the one-line entry for Toddler's One-Line Negotiation."""

import os

LINE = "I can't eat that potato now, a pea touched it and made it pea-flavored."


def main() -> None:
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise ValueError("entry must be 1-120 non-whitespace characters")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
