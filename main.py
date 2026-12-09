#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — entry program.

Writes one short, funny Yelp review written by a dog about bath time to
``entry.txt`` in the output directory (``$MAKEFUN_OUTPUT_DIR``, default
``/output``). Standard library only; runs in a stock python:3.13 image with
no network and no third-party packages.

The review (157 characters, one line, no trailing newline):

    ★☆☆☆☆ Bath time: they got me wet, stole every smell I owned, and
    rubbed me dry like a car wash. One star. I came out smelling like a
    candle and I am furious.

Why this review: the brief asks for a dog's Yelp review of everyday life,
judged on dog logic before the punchline, with the star rating part of the
joke. A bath steals a dog's smells, and smells are a dog's identity — so
smelling good is the punishment, which makes the one-star rating the joke
itself. The last line ("I came out smelling like a candle and I am
furious") re-reads the whole review: the thing humans call clean is the
thing the dog calls ruined.
"""

import os

# The review. One line, 157 characters, valid UTF-8, no trailing newline.
REVIEW = (
    "★☆☆☆☆ Bath time: they got me wet, stole every smell I owned, "
    "and rubbed me dry like a car wash. One star. I came out smelling "
    "like a candle and I am furious."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
