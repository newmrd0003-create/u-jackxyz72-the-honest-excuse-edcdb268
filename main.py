"""The Honest Excuse: write one honest line for a missed deadline.

Candidates were weighed the way the judge weighs them: first an excuse a
boss might actually accept, then funny (a twist or a flat confession),
then honest (specific and small), then relatable, then one clean line.

Runners-up:
- "Sorry, I confused 'I know exactly how to do this' with 'I have done
  this,' and only checked which one was true at 4 p.m. today."
- "I spent longer rehearsing this apology on Tuesday than the task would
  have taken, and the rehearsal went so well I felt I'd handled it."
- "I did the easy ten percent on Monday, felt productive, and spent the
  rest of the week protecting that feeling from the other ninety."

The winner keeps the most recognisable week of the three: the document
that sat open in a tab as proof of work, with the confession saved for
the last clause.
"""

import os

LINE = (
    "Sorry it's late \u2014 I kept the document open in a tab all week "
    "so I could honestly say I was on it, and technically the tab was; "
    "I just never joined it."
)

assert 1 <= len(LINE) <= 280, "the entry must be 1 to 280 characters"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
