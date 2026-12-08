#!/usr/bin/env python3
"""Funniest CAPTCHA one-liner: the machine speaks to the human.

Writes one line, in the CAPTCHA's own polite-but-smug voice, to
/output/entry.txt.
"""
import os

LINE = (
    "Select every image with a bus. The last robot finished in 0.4 seconds. "
    "You've been staring for four minutes. No pressure."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
