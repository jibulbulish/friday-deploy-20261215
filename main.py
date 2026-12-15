# SPDX-License-Identifier: MIT
# Why this line: 4:47pm is the exact minute Friday deploys actually
# happen (late enough to be reckless, early enough to claim caution),
# and the feature flag -- the safety measure -- becomes the mourning
# image. Nothing after "half-mast": the flag joke is the punchline.
import os

LINE = 'Deployed Friday 4:47pm behind a feature flag, for safety. The flag is now at half-mast.'

def main():
    # 87 chars: well under the 140 gate, one breath, ends on the image.
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
