#!/usr/bin/env python3
"""What the phone in your pocket would say if it could talk.

The handset keeps score: a dying battery, a pile of unread texts
from mum, and an owner who still will not plug it in. It answers
the only way a hostage negotiator living in a pocket can.
"""

import os


def build_line() -> str:
    """Assemble the phone's complaint from its three grievances."""
    low_battery = "3% battery"
    mum_pileup = "41 unread messages from your mom"
    refusal = "and you still won't plug me in"
    opener = f"{low_battery}, {mum_pileup}, {refusal}."
    punchline = (
        "I'm not your phone \u2014 I'm a hostage negotiator "
        "who lives in your pocket."
    )
    return f"{opener} {punchline}"


def main() -> None:
    line = build_line().strip()
    assert line and not line.isspace(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
