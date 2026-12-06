"""One Line, No Mercy: Roast Your Codebase — entry writer.

Writes the roast line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only; deterministic — two runs write identical bytes.
"""

import os
from pathlib import Path

# The roast: one line, 170 chars, about the 4,000-line utils.py nobody owns.
ROAST = (
    "Every module imports your 4,000-line utils.py, the only person who "
    "understood it left in 2019, and the TODO at the top still says "
    "'fix before launch' — four launches ago."
)


def main() -> None:
    # Gate: the roast must fit the competition's 1–180 character window.
    assert 1 <= len(ROAST) <= 180, f"roast is {len(ROAST)} chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(ROAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
