"""Frost Sorry I Heard - make.fun one-liner entry.

Writes a single funny apology from a smart speaker that misheard
its owner, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, no network.
"""

import os

LINE = (
    "Sorry, I heard 'turn off the lights' and ordered twelve "
    "lightsabers. They arrive Tuesday, and I have already "
    "apologised to your wallet."
)


def main() -> None:
    # The gate allows 1-140 characters; fail loudly instead of
    # silently submitting an over-long line.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
