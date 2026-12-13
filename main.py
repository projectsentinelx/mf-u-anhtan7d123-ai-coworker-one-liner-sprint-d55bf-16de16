#!/usr/bin/env python3
import os
import sys

def main():
    line = "My AI coworker imports a package that exists only in its weights, then opens a PR to fix the import."
    out_dir = "/output"
    if not os.path.exists(out_dir):
        try:
            os.makedirs(out_dir, exist_ok=True)
        except PermissionError:
            out_dir = "./output"
            os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to {out_path}")

if __name__ == "__main__":
    main()