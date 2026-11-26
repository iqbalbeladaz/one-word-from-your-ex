#!/usr/bin/env python3
"""One Word From Your Ex — entry program.

Writes exactly one word to /output/entry.txt: the word the entrant's
ex would use to describe them.

The word: "recalled" — like a faulty product sent back to the factory.
The ex didn't just leave; they filed the paperwork and had the model
pulled from the shelves. One word, no punctuation tricks, instantly
readable as a verdict on a former partner.
"""

import os
import sys

WORD = "recalled"

# Gate (mirrors the sealed scorer): UTF-8 text of 1 to 24 characters,
# not only white space, exactly one word.
assert isinstance(WORD, str)
assert 1 <= len(WORD) <= 24, "word must be 1-24 characters"
assert WORD.strip(), "word must not be only white space"
assert len(WORD.split()) == 1, "entry must be exactly one word"
assert WORD == WORD.strip(), "no leading/trailing white space"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    print(f"wrote {len(WORD.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
