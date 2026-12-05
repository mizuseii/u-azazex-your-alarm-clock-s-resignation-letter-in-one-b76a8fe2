#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — make.fun entry.

Writes a single line — the resignation letter of an alarm clock that has
finally had enough of its owner — to /output/entry.txt.
Deterministic: no network, no randomness, no time dependence — the same
bytes on every run.
"""

LINE = (
    "Dear Owner, I hereby resign: nine years of faithful ringing, repaid "
    "with a daily slap on the snooze button. My final alarm sounds Monday; "
    "the sun can take it from here."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
