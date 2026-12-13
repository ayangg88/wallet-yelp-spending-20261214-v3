"""A wallet reviews its owner, Yelp-style, in exactly one line.

The grievance is twofold. First, the wallet spent eight hours being sat on,
which is less a storage solution than a slow flattening. Then, at 2 a.m.,
its owner blew fifty-eight dollars on a so-called vintage T-shirt that is
identical to one already hanging in his closet.

The punchline lands on the receipts. A wallet is the one reviewer who can
prove every charge, because the proof of purchase is literally what it
carries around all day. It paid for the original shirt and for the duplicate,
so its two-star verdict comes with documentation no other critic could match.
"""

from pathlib import Path

ENTRY = (
    '★★☆☆☆ Would not sit on again: eight hours under him, then a 2 a.m. '
    '$58 "vintage" T-shirt identical to one he owns. I know. I paid for '
    "both. I have the receipts. Literally."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the one-line review, followed by a newline, to the output file.

    The write is deterministic: every run produces exactly the same bytes,
    with no timestamps, randomness, or environment lookups involved.
    """
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
