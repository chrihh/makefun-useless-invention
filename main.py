"""Entry for make.fun bounty u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.

Writes the approved one-line pitch to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set). The line is
exactly 200 characters, the kit's maximum, so it is written with no
trailing newline.
"""

import os

LINE = (
    "Introducing the Snooze Button for People: a hat that, when tipped, "
    "legally ends any conversation. Side effects include promotion to "
    "'mysterious'. Pre-order now — the hat has already left this meeting."
)


def main() -> None:
    # The gate accepts 1-200 characters; fail loudly rather than write
    # an entry the scorer would mark invalid.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
