"""Make the Judge Laugh in One Line.

Writes a single funny one-liner to /output/entry.txt.

Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space. Only a valid entry goes
before the judge; an invalid one is listed with 0 and no rate.
"""

import os

MIN_LEN = 1
MAX_LEN = 200

LINE = (
    "The judge asked if I had anything to say before sentencing, "
    "so I told a joke \u2014 now I'm doing life, but the court "
    "reporter's still laughing."
)

OUTPUT_PATH = "/output/entry.txt"


def build_line():
    """Return the one-liner exactly as it will be written."""
    return LINE


def validate_line(text):
    """Check the gate: 1-200 chars, not whitespace-only, one line."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(
            "entry length %d outside %d-%d" % (len(text), MIN_LEN, MAX_LEN)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated line to path, creating its directory."""
    validated = validate_line(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated)
    return path


def main():
    line = build_line()
    write_entry(line)
    print("wrote %d chars to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
