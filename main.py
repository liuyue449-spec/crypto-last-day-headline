#!/usr/bin/env python3
"""Write the newspaper headline from crypto's last day to entry.txt.

Deterministic: the same headline, byte for byte, on every run.
By default writes /output/entry.txt (the path the grader reads).
Set MAKEFUN_OUTPUT_DIR to write entry.txt into that directory instead
(for local checks).
"""

import os

HEADLINE = "CRYPTO, 17, DIES SUDDENLY; IN LIEU OF FLOWERS, THE FAMILY ASKS FOR YOUR SEED PHRASE"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()
