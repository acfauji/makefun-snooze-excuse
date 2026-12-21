"""make.fun entry: drop the snooze excuse into /output/entry.txt for the gate."""

import os

QUIP = "Five more minutes: my left arm is asleep under me, and I can't leave a man behind."
BUDGET = 200


def deliver() -> None:
    body = QUIP.strip()
    if len(body) < 1 or len(body) > BUDGET:
        raise ValueError(f"excuse must fit in {BUDGET} characters, got {len(body)}")
    folder = os.path.join(os.sep, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(body)


deliver()
