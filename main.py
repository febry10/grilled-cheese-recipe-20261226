"""One-line recipe for the perfect grilled cheese sandwich.

Writes a single cookable sentence (195 characters, one line, no trailing
newline) to /output/entry.txt -- or to entry.txt beside this file when
/output is not available -- so the file holds exactly the one line the
judge reads. Pure standard library, deterministic, no outside access.
"""

import os

os.umask(0o022)

RECIPE = (
    "Spread mayonnaise on the outside of two thick sourdough slices, "
    "sandwich grated sharp cheddar and Gruyere between them, and fry "
    "covered on low heat 3 minutes a side, rest 1 minute before slicing."
)


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
