"""It Forgave Itself: a one-line entry about life with an AI assistant.

The program writes a single short line to the output directory, where the
grader reads it as the whole entry. Nothing else is printed or produced.
"""

import os

# The entry itself: a single line, comfortably inside the character cap.
LINE = (
    "I apologized to my AI for snapping at it, then asked it to help "
    "word the apology \u2014 so it has now forgiven itself on my behalf."
)


def main() -> None:
    """Write the line to entry.txt inside the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
