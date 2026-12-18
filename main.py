"""Writes one excuse line to /output/entry.txt."""

import os

LINE = (
    "Sorry, my calendar renamed it 'Lunch With Greg' and I spent "
    "an hour being stood up by Greg."
)


def main():
    # One sentence, 18 words, well under the 150-character gate.
    assert len(LINE.split()) <= 20
    assert len(LINE) <= 150
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
