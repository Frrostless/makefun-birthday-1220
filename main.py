"""Birthday excuse entry, v2: celebrated hard last Thursday.

Writes one line (at most 200 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) and prints it. Five finalist
versions were committed as successive revisions of this file,
chosen from an 18-candidate pool across six premise clusters;
the champion is the last revision.
"""

import os

ENTRY = "Sorry, I celebrated you hard last Thursday — raised a glass, told the waiter it was your birthday, and got a free dessert in your honour."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
