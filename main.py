#!/usr/bin/env python3
"""Write the winning one-star review of the Moon to /output/entry.txt.

Entry for make.fun's "The Moon Gets One Star" bounty: a single one-star
review of the Moon, at most 120 characters. Deterministic, no network,
no input: the review is a constant, verified against the gate limits
(1-120 chars, UTF-8, not only whitespace) before it is written.
"""

import os

REVIEW = "One star. Half the month it's barely there. The other half it's full of itself. Literally."


def main():
    assert 1 <= len(REVIEW) <= 120, "review must be 1-120 characters"
    assert REVIEW.strip(), "review must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    # Round-trip assert: what landed on disk must be exactly the review.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == REVIEW, "round-trip mismatch"


if __name__ == "__main__":
    main()
