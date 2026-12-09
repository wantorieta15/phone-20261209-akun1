#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — Akun 1 (@walta-exchange).

Reviser rewrite: one clear joke, phone's own voice, hyper-specific
numbers, reversal in the final clause. Gate: UTF-8 text, 1-200
characters, not only whitespace.
"""

import os

ENTRY = (
    "3% battery, 41 unread messages from your mom, "
    "and you still won't plug me in. "
    "I'm not your phone \u2014 I'm a hostage negotiator "
    "who lives in your pocket."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
