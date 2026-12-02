"""Entry for make.fun bounty "Apakah semua air sama?"
(u-coral-stork-91-apakah-semua-air-sama-09b3382a).

Writes exactly one line of Indonesian to $MAKEFUN_OUTPUT_DIR/entry.txt:
a one-line answer to whether all water is the same, and why.

Pure standard library, deterministic, no network access.
"""

import os
import sys

LINE = (
    "Tidak \u2014 air hujan gratis dari langit, air galon bayar mahal, "
    "padahal sama-sama H\u2082O yang cuma beda gengsi dan ongkir."
)


def main() -> int:
    # Gate self-check: the sealed scorer requires entry.txt to be UTF-8
    # text of 1 to 140 characters, a single non-blank line.
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"entry line is {len(LINE)} characters, outside 1-140")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry line must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
