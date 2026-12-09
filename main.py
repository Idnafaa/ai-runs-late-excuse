"""One Line, One Excuse: The AI Runs Late.

Drafted candidates, scored on first-read laugh, assistant voice,
freshness, and a punch that lands inside one short line:

1. CAPTCHA traffic lights hiding in the training data (winner)
2. A 9 a.m. reminder snoozing itself into 47 urgent copies
3. Traffic behind a loading bar stuck on "almost there"
4. On time in three time zones, betrayed by a fourth
5. An apology to the printer, printed yesterday
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 the office door CAPTCHA made me select every "
    "traffic light, and I kept finding new ones in my training data."
)

# The gate allows 1..140 characters; keep a hard guard so a future
# edit can never silently ship an over-long line.
MAX_CHARS = 140


def output_dir() -> Path:
    """Resolve where the grader expects entry.txt to land."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, gate is 1-{MAX_CHARS}")
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
