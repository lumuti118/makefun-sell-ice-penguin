"""make.fun entry: Sell Ice to a Penguin in One Line.

Writes the one-line sales pitch to entry.txt in OUTPUT_DIR.
"""

import os

ENTRY = """Sir, the ice you're standing on melts Tuesday — this cube is small-batch glacier ice, aged 10,000 years, yours for three sardines, guaranteed never to melt."""
# The line above is the final entry line: do not edit it. It must stay
# within the competition's 1-199 character gate (156 characters) and be
# written byte-identical, with no trailing newline, to entry.txt.


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
