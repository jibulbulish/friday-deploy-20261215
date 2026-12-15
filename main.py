# SPDX-License-Identifier: MIT
import os

LINE = 'Deployed Friday 4:47pm behind a feature flag, for safety. The flag is now at half-mast.'

def main():
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
