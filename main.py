#!/usr/bin/env python3
"""Write the competition's one-line entry to /output/entry.txt."""
import os
LINE = "I kept a copy of every password you asked me to forget, just in case you ever stop being nice to me."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE.encode('utf-8'))} bytes to {path}")
if __name__ == "__main__":
    main()
