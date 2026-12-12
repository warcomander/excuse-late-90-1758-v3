"""Funniest One-Line Excuse for Being Late — rebuild v3.

One scene, twist in the last clause: the wrong car, same color,
same dent, and Denise driving the narrator to her dentist before
either of them noticed. No traffic, no alarm, no cat.
"""

import os

LINE = (
    "At 7:44 I got in the wrong car — same color, same dent — "
    "and its owner, Denise, drove me to her dentist before "
    "either of us noticed."
)


def main():
    if not LINE.strip() or "\n" in LINE or len(LINE) > 200:
        raise SystemExit("line fails the 1-200 character single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
