"""Nine minutes is all a Friday typo needs to become infrastructure.

The clock times do the escalation: 4:58 confidence, 5:07 PagerDuty,
and a weekend quietly transferred to the on-call rota.
"""

import os
from pathlib import Path

TEXT = "I deployed at 4:58 p.m. Friday to fix one typo; by 5:07 the typo was load-bearing and PagerDuty had booked my whole weekend."


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
