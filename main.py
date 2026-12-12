"""Your Instant Noodles' One-Line Yelp Review — make.fun bounty entry.

Writes one line (max 199 chars) to /output/entry.txt: a pack of instant
noodles reviewing, Yelp-style, the person who boils it at 2am.
"""

import os

LINE = (
    "★★☆☆☆ Third night this week he boils me at 2am, eats from the pot "
    "over an assignment due at nine, and calls it self-care. I'm not "
    "dinner; I'm a cry for help with seasoning. See you Thursday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
