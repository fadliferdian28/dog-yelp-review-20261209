#!/usr/bin/env python3
"""Write a dog's one-line Yelp review to <MAKEFUN_OUTPUT_DIR>/entry.txt.

Stdlib only. Writes exactly one file and nothing else into the output dir.

Dog logic: the vacuum is not docked stars for being loud — loud is
honest work. It loses them for taking every crumb on the floor and
giving nothing back: no belly rub, no snack, no tip for the house dog.
"""

import os
import sys

REVIEW = (
    "★★☆☆☆ The vacuum roared in, swallowed my crumbs, and chased me "
    "under the couch — two stars, because it never once offered a belly "
    "rub or a single snack."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
