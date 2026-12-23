#!/usr/bin/env python3
"""Write one funny line: the New Year's resolution I already broke, and how."""

import os

LINE = (
    "My New Year's resolution was to stop procrastinating—"
    "I'll start tomorrow, I decided on January 2nd."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 160, "line must be 1-160 characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters")


if __name__ == "__main__":
    main()
