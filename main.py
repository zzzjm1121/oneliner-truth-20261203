#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest line to entry.txt: a one-sentence,
unpopular truth about human nature — most people don't want advice,
they want someone to agree with the decision they already made.
Stdlib only. Reads nothing from outside the repo.
Output goes to MAKEFUN_OUTPUT_DIR if set, else /output.
"""

import os

LINE = "Most people don't want advice, they want someone to agree with the decision they already made."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
