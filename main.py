#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — Kiko's entry.

The upgrade is not a cooking technique, it is plating and theatre:
the soft egg goes BESIDE the noodles, never on top, so the eater
cracks it open themselves and turns a cheap bowl into a ceremony.
Stdlib only, deterministic, one line of output, no side effects
beyond writing the entry file the grader reads.
"""

import os

LINE = (
    "Put the soft egg beside the noodles, not on top, "
    "and let the eater crack it open \u2014 "
    "instant noodles, now a ceremony."
)


def main() -> int:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(os.path.join(out_dir, "answer.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
