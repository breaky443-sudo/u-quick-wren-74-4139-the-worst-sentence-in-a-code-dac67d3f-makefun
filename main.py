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

Why this line works: it is a confession, not a criticism. The worst
sentence in a review is not an insult -- it is the reviewer admitting
the approval was hollow. The first clause sounds reassuring ("I
approved it") and the second clause takes it straight back ("I just
skipped the diff"). Billing logic is the part nobody wants to be the
thing that went unread, which is why every developer who has ever
reviewed code recognizes the sentence instantly.
"""

import os

# Two clauses, joined in order: the reassurance, then the confession.
# The comma after "it" is the hinge -- everything before it sounds
# fine, everything after it is the problem.
_CLAUSES = (
    "I approved it,",
    "I just skipped the diff where you rewrote the billing logic.",
)
LINE = " ".join(_CLAUSES)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    # Resolve the path before writing so a relative ENTRY_OUTPUT is
    # anchored to the caller's working directory, not to this file.
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Never write an empty entry: a blank line would pass silently and
    # fail the length gate downstream, so refuse loudly instead.
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; the default umask would already give 0644, but
    # set it explicitly so the file is correct under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
