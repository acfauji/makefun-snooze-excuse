"""Snooze-excuse entry for make.fun.

Writes the excuse -- one line, the only text the gate and the judge read --
to /output/entry.txt, and keeps it inside the gate's 200-character cap.
"""

from pathlib import Path

EXCUSE = "Five more minutes: my left arm is asleep under me, and I can't leave a man behind."

MAX_CHARS = 200
OUT = Path("/output/entry.txt")


def main() -> None:
    # Collapse any stray whitespace so the file is exactly one line.
    line = " ".join(EXCUSE.split())
    if not line or len(line) > MAX_CHARS:
        raise SystemExit(f"the excuse must be 1-{MAX_CHARS} characters, got {len(line)}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
