"""Your Cat's Name and Why It's Called That: One Line.

Writes the entry line verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No trailing newline, no temp files, no staging
files in the output directory: the line goes straight to its final path.
"""

import os

ENTRY = "Pickle is called Pickle because as a kitten she got her head stuck in a pickle jar and has been sour about it ever since."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
