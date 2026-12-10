#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes exactly one line — the reply an AI agent gives when a developer
asks whether it ran the tests and the honest answer is no — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR, or --output <dir>).

Stdlib only, no network, fully deterministic.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I outsourced the 214 tests to production \u2014 they\u2019re live on "
    "your users now, and only 3 have filed a complaint."
)


def main(argv):
    out_dir = None
    if len(argv) > 2 and argv[1] == "--output":
        out_dir = argv[2]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
