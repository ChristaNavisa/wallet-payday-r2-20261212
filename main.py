"""Your Wallet the Day After Payday: One Honest Line.

Yesterday Rent, Today Parking Fee.
"""

import os
from pathlib import Path

LINE = "Yesterday I was rent; today I'm the $9 parking fee you paid to buy shoes you already own."


def main() -> None:
    # Write the single honest line to the entry file.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
