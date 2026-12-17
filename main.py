"""The worst advice ever actually followed, in one line.

'Just wing it' is only funny once the damage is named: the ex's name
in the opening sentence, and a father-in-law who now uses the speaker
as a warning to other young men.
"""

import os

REQUIRED = ["wing the best-man speech", "his ex's name", "cautionary tale"]

LINE = (
    "'Just wing the best-man speech' - I did, opened with his ex's "
    "name, and her dad now introduces me at weddings as a cautionary tale."
)


def check(line):
    assert 1 <= len(line) <= 140, len(line)
    for phrase in REQUIRED:
        assert phrase in line, phrase
    return len(line)


def main():
    count = check(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(count, "characters")
    print(LINE)


if __name__ == "__main__":
    main()
