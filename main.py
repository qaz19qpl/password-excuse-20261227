#!/usr/bin/env python3
"""Forgot Your Password Again: one funny line, at most 140 characters."""
import os
import sys

LINE = (
    "Sorry, it was my ex's birthday, and since the breakup my brain's "
    "been aggressively deleting her\u2014apparently including March 14th."
)


def main() -> int:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text and "\r" not in text
    assert text.encode("utf-8").decode("utf-8") == text
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print(text)
    print(len(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
