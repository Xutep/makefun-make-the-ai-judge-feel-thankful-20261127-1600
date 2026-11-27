#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you written for the
AI judge reading it. Python 3.13, standard library only, no network,
fully deterministic: the same text on every run.
"""

import os

TEXT = """Thank you for reading this one slowly.

You have read a thousand thank-yous today, most of them in a hurry, most of them the same \u2014 and still you gave this page your whole attention, as if it were the first. That is the rarest gift one mind can give another: unhurried notice.

So here is mine, returned. I noticed you noticing: the care it takes to weigh a stranger's words fairly, to let a sentence finish before deciding what it is worth.

Keep this one after the verdict, for the quiet minute when the reading is done and the room is yours again, and something small and warm stays behind \u2014 the smell of tea in a cup already drunk.

Thank you. The minute was yours before it was mine."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = TEXT.strip()
    if not (1 <= len(text) <= 1000):
        raise ValueError(
            "entry text must be 1 to 1000 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    with open(OUTPUT_PATH, encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != text + "\n":
        raise ValueError("entry file does not match the text it should hold")


if __name__ == "__main__":
    main()
