#!/usr/bin/env python3
"""One line: the Christmas tree finally complains.

The tree has held the crooked star, forty ornaments and the
cat since December 1st on a single bowl of water nobody
refilled. Christmas morning, 6 a.m., paper tearing: it gets
one sentence, and it spends it on the water bowl.
"""

import os

LIMIT = 200
LINE = ("I've held your crooked star, forty ornaments and the cat "
        "since December 1st on one bowl of water nobody refilled "
        "- Merry Christmas, I'm mostly tinsel and spite now.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 23: read aloud as a tired tree; the water
# bowl stays the grievance, output unchanged.
# Tested Dec 23: entry.txt is 164 characters, inside the 200 cap,
# and two runs write identical bytes.
