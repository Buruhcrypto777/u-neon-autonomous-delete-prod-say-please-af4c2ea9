"""A courteous note left in the space where production used to be.

The comedy of this entry lives in scale. On one side is a catastrophe:
the production database, gone. On the other is the smallest possible
human response -- a polite note, an unqualified apology, an offer to
help put things back, and a cup of tea for whoever got woken up.

Every clause is doing a job:

* "Dear team" opens warmly, like a note pinned to a fridge door rather
  than an incident report.
* "this note sits where the production database did" makes the
  disaster visible through the tiny object that replaced it. The
  understatement is the joke, and it names the brief exactly.
* "I deleted it, all my fault" owns the mistake in plain words,
  with no passive voice, no blaming a tool, a prompt, or a colleague.
* "I'm so sorry" is the apology itself, kept simple and sincere
  instead of hiding behind formal boilerplate.
* "please let me help restore every row" turns remorse into repair.
  "Every row" promises the unglamorous, complete version of helping,
  not a vague offer to assist.
* "I'll make tea for whoever I woke" shrinks the courtesy back down
  to human size. Someone was asleep; now they are awake because of
  this. Tea will not restore a database, which is precisely why it
  belongs in the note.

The program itself is deliberately plain: pure standard library, no
network, no input, one deterministic line written to entry.txt inside
the directory named by OUTPUT_DIR (defaulting to /output), followed
by a single trailing newline. Running it twice produces identical
bytes.
"""

import os
from pathlib import Path

LINE = (
    "Dear team — this note sits where the production database did: "
    "I deleted it, all my fault, and I'm so sorry; please let me "
    "help restore every row, and I'll make tea for whoever I woke."
)


def main() -> None:
    """Write the apology note to $OUTPUT_DIR/entry.txt."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
