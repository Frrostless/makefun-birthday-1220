"""Birthday excuse entry, v5 champion: 12/06 read as June 12th.

Writes one line (at most 200 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) and prints it. Five finalist
versions were committed as successive revisions of this file,
chosen from an 18-candidate pool across six premise clusters;
the champion is the last revision.
"""

import os

ENTRY = "Sorry, I saved your birthday as 12/06, read it as June 12th, and have been early with total confidence for exactly six months."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
