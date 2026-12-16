"""Write the bank-text one-liner entry to entry.txt and print it.

The output directory comes from MAKEFUN_OUTPUT_DIR and defaults to
/output. Standard library only; the output is fully deterministic.
"""

import os
from pathlib import Path

ENTRY = "Hi, it's your balance: $3.12. That 2 A.M. purchase was bold, and I say this as the one who paid for it."


def validate(entry: str) -> None:
    """Guard the brief: a single line under 180 characters."""
    if not entry.strip() or "\n" in entry or len(entry) >= 180:
        raise ValueError("entry must be one line under 180 characters")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
