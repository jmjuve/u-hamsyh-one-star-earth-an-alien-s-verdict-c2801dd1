"""One-Star Earth: An Alien's Verdict.

A tiny program that writes a single two-sentence, one-star review of planet
Earth, filed by a disappointed alien tourist, to entry.txt.

Output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise ./out
(so the harness can point it at /output). The review itself is a fixed
string composed for this competition -- a traveller's complaint that turns
an airport shuttle into a strange local transport ritual, lands one
specific grievance (paying in crumpled paper), and ends with the verdict.
"""

import os
import sys

REVIEW = (
    "The airport shuttle was a wheezy metal box that stopped every hundred "
    "metres to swallow more passengers, and the driver made me pay in "
    "crumpled paper. "
    "One star -- I came for the famous blue oceans and left with a parking "
    "ticket clamped to my saucer."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    print(f"wrote {path} ({len(REVIEW)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
