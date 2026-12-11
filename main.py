"""The Robots Moved In: One-Line Joke Contest.

Writes a single-line joke about robots quietly taking over everyday
life to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (or the current
directory when the variable is unset).
"""

import os

JOKE = "My robot vacuum has opinions about my floor, my shoes, and \u2014 since Tuesday \u2014 my life choices."


def emit() -> str:
    """Write the joke to entry.txt and return the output path."""
    assert "\n" not in JOKE, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")
    return path


if __name__ == "__main__":
    print(emit())
