#!/usr/bin/env python3
"""Writes one original funny line to /output/entry.txt. Stdlib only,
deterministic, no network access. The line is embedded below."""
import os

LINE = "The fridge said: just eat the leftovers from last Tuesday — what's the worst that could happen, food poisoning or character development?"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
