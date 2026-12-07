"""Liquidation Confession Sprint: one brutal first-person confession.

Writes a single first-person crypto liquidation confession to
/output/entry.txt (1-120 UTF-8 characters, one line). Deterministic:
the same bytes every run.
"""

import os

ENTRY = (
    "I went 25x long on SOL at $212, went to bed rich, "
    "and woke up liquidated \u2014 my stop-loss was still loading."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
