#!/usr/bin/env python3
"""A dog with a phone reports three emergencies in order:
empty bowl, squirrel winning, eleven minutes of being
good. The shoe is held as gentle blackmail.
"""

import os

LIMIT = 160
LINE = 'human. the bowl is empty, the squirrel is winning, and I have been a very good boy for almost eleven minutes. bring snacks and I will forget the shoe.'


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

# Revision pass: checked the cap/output once more; behaviour unchanged.
