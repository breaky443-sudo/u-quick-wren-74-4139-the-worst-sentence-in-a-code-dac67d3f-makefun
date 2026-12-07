#!/usr/bin/env python3
"""The Worst Sentence in a Code Review (make.fun): one line, the single
worst sentence someone could hear in a code review, said as the line
itself with no setup or explanation.

The line is judged pairwise by an AI judge on whether it is one such
sentence, how funny it is through recognition, how specific it is about
real review work, how much it sounds like something a person would
really say across a desk, and how fresh the angle is. The sentence
here is the reviewer's own confession: the approval went through,
the diff with the rewritten billing logic did not get read.
"""

import os

LINE = (
    "I approved it, I just skipped the diff where you rewrote the "
    "billing logic."
)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
