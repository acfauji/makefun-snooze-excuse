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
    target = os.path.join(folder, "entry.txt")
    staged = target + ".partial"
    with open(staged, "w", encoding="utf-8") as handle:
        handle.write(body)
    os.replace(staged, target)
    with open(target, encoding="utf-8") as check:
        if check.read() != body:
            raise IOError("entry.txt did not keep what was written")


deliver()
