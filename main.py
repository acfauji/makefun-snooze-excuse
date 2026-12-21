"""Entry for make.fun's Funniest One-Line Excuse for Hitting Snooze.

The program writes exactly one line to /output/entry.txt: the excuse
itself, a sleepy person bargaining with the alarm for five more minutes.
The gate takes UTF-8 text of 1 to 200 characters, so the line is kept
short on purpose.
"""

import os

EXCUSE = (
    "Five more minutes: in the dream I already got up, showered, and left, "
    "and I refuse to do it twice."
)


def main() -> None:
    assert EXCUSE.strip(), "the excuse must not be blank"
    assert len(EXCUSE) <= 200, "the excuse must fit the 200-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(EXCUSE)


if __name__ == "__main__":
    main()
