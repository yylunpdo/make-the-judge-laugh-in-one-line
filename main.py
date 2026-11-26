"""Make the Judge Laugh in One Line.

Writes a single funny one-liner to /output/entry.txt.

Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space. Only a valid entry goes
before the judge; an invalid one is listed with 0 and no rate.

The line is built from three beats -- setup, turn, payoff -- joined
into one sentence, so the laugh lands at the end instead of being
explained.
"""

import os
import sys

MIN_LEN = 1
MAX_LEN = 200

# The joke, as three beats. The setup puts the speaker in court,
# the turn makes the joke the alibi, the payoff is the court
# reporter still laughing while the sentence stands.
SETUP = "The judge asked if I had anything to say before sentencing,"
TURN = "so I told a joke \u2014"
PAYOFF = "now I'm doing life, but the court reporter's still laughing."

OUTPUT_PATH = "/output/entry.txt"


def build_line():
    """Join the three beats into the single entry line."""
    parts = [SETUP, TURN, PAYOFF]
    return " ".join(parts)


def validate_line(text):
    """Check the gate: 1-200 chars, not whitespace-only, one line."""
    if not isinstance(text, str):
        raise TypeError("entry must be str, got %s" % type(text).__name__)
    length = len(text)
    if length < MIN_LEN:
        raise ValueError("entry too short: %d chars" % length)
    if length > MAX_LEN:
        raise ValueError("entry too long: %d chars (max %d)" % (length, MAX_LEN))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Validate the line, then write it to path (creating its dir)."""
    validated = validate_line(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated)
    return path


def main(argv=None):
    """Build, validate and write the one-liner; print its length."""
    line = build_line()
    path = write_entry(line)
    print("wrote %d chars to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
