#!/usr/bin/env python3
"""Write the one unsent line to /output/entry.txt.

The joke is built from one exact, typed-and-deleted moment: the boss
forwards the author's own email back late on a Friday with a bare
"thoughts?", and the honest answer names the real bottleneck.
"""

import os

# The moment, the quote, and the answer are kept separate so the line
# reads as a reply the author actually drafted, not a generic complaint.
MOMENT = "You forwarded my own email back to me Friday at 11:47pm"
QUOTE = "with 'thoughts?'"
ANSWER = "yes: you're the bottleneck you keep scheduling meetings about."


def build_line() -> str:
    """Assemble the single line, exactly as it would be sent."""
    return f"{MOMENT} {QUOTE} \u2014 {ANSWER}"


def main() -> None:
    line = build_line()
    # Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
    assert 1 <= len(line) <= 200, len(line)
    assert line.strip(), "line must not be blank"
    line.encode("utf-8")  # raises if the line is not valid UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
