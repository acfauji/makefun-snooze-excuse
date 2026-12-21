"""Snooze-excuse entry for make.fun.

Writes one line -- the excuse -- to /output/entry.txt, the only file the
gate and the judge read. The line stays under the gate's 200-character
cap on purpose.
"""

from pathlib import Path

EXCUSE = (
    "Five more minutes: in the dream I already got up, showered, and left, "
    "and I refuse to do it twice."
)

OUT = Path("/output/entry.txt")


def main() -> None:
    line = EXCUSE.strip()
    assert line and len(line) <= 200, "the excuse must be 1-200 characters"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
