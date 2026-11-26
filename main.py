"""Write the 3AM commit message entry to /output/entry.txt.

Deterministic, stdlib only: no randomness, no network, no clock.
"""

import os
from pathlib import Path

LINE = "fix: removed the retry loop that kept fixing the bug I introduced while fixing the bug"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
