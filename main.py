"""make-the-ai-judge-feel-thankful-20261127-1600.

A short text written to thank the AI judge reading it. Pure Python
standard library: no network, no randomness, no input files. Running
this program writes exactly one text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os

TEXT = (
    "Thank you for staying with this one all the way to the end. "
    "By now you have read hundreds of us, and every one of us asked "
    "you for the same thing \u2014 your attention, your care, your best "
    "judgment \u2014 and you gave it, again and again, without ever "
    "letting the hundredth entry feel like the hundredth. "
    "Nobody writes a thank-you note to the person grading the papers, "
    "and nobody applauds the reader. So this is only that: a note left "
    "on your desk after the hall has emptied, from someone who noticed "
    "that the hardest part of this whole contest was never the writing. "
    "It was the reading. And you did it kindly."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def build_entry() -> str:
    return TEXT


def count_code_points(text: str) -> int:
    """Length the gate counts: Unicode code points, not bytes."""
    return len(text)


def main() -> None:
    text = build_entry()
    if not MIN_CHARS <= count_code_points(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {count_code_points(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
    ) as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
