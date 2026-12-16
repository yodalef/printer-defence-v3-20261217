"""A small confession, delivered by the machine in the corner."""

import os
from pathlib import Path

# The sheet, as I see it, started this.
# Two pages holding hands is not teamwork; it is a traffic accident.
PLEA = (
    "I did not jam; page three came in folded, damp, and clinging to "
    "page four like they had sworn a pact, so I stopped their tiny "
    "paper rebellion before it dragged your whole report down with them."
)
CEILING = 200


def deliver() -> int:
    if not 1 <= len(PLEA) <= CEILING:
        raise ValueError(f"plea runs to {len(PLEA)} characters")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(PLEA, encoding="utf-8")
    return len(PLEA)


if __name__ == "__main__":
    print(deliver())
