#!/usr/bin/env python3
"""BravelyNotMakingTheCall: one honest excuse for a missed deadline.

It writes one line to ``entry.txt`` in the output directory
(``OUTPUT_DIR`` if set, otherwise ``/output``). Standard library only,
no network access, and fully deterministic: each run emits identical bytes.
"""

import os
import shutil
from pathlib import Path

# The excuse. "90% done since Monday" is the part a boss can work
# with: the work is nearly there, and the blocker is named. The last
# 10% being one four-minute phone call, bravely not made for three
# days, is the confession that is slightly too honest to be safe --
# a trivial task holding a whole project hostage, which is a week
# almost anyone with a job recognises.
LINE = (
    "It's been 90% done since Monday \u2014 the last 10% is one "
    "four-minute phone call I've spent three days bravely not making."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    # Clear stale contents only. The output directory itself may be a
    # mount point in the grading sandbox, so it is never removed.
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
