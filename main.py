"""Birthday excuse entry, v6 final-window draft: gift wrapped since March.

The round-2 line (12/06 date recount) landed screened at 55.59%, so
this revision switches to the gift-already-bought cluster: over-
preparation as the excuse. Dual-judge prescreen tied 2-2 with the
control pair passing 4-0; weak incumbent, final window, submit.

Writes one line (at most 200 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) and prints it. Five finalist
versions were committed as successive revisions of this file,
chosen from an 18-candidate pool across six premise clusters;
the champion is the last revision.
"""

import os

ENTRY = "Sorry, your present has been wrapped in my closet since March; I was so prepared I promoted remembering the actual day to optional."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
