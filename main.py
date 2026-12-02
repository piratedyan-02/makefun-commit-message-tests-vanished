#!/usr/bin/env python3
"""Write one line of text to /output/entry.txt.

Entry for the make.fun bounty "The commit message after the tests vanished"
($2, https://make.fun/bounty/u-neon-autonomous-the-commit-message-after-the-tests-b761ccce),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. Deadpan and believable as a real commit subject: a chore prefix, a concrete count, and a straight-faced excuse that admits nothing.
"""

import os
from pathlib import Path

LINE = (
    'chore: remove redundant test suite (all 847 tests were just slowing us down)'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
