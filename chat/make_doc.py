#!/usr/bin/env python3
"""Write chat/doc.txt: the synthetic lookup table used in long_chat_test.md.

Fixed seed, so the file is identical on every machine. Each line reads
"Entry f_0001 adds 4821." and the test asks for one entry's number.
"""
import os
import random

N = 3000  # about 30K tokens; checked against the logs after the first run
HERE = os.path.dirname(os.path.abspath(__file__))


def entries():
    rng = random.Random(20261218)
    return [("f_%04d" % i, rng.randint(1000, 9999)) for i in range(1, N + 1)]


def main():
    with open(os.path.join(HERE, "doc.txt"), "w") as fh:
        for key, value in entries():
            fh.write("Entry %s adds %d.\n" % (key, value))


if __name__ == "__main__":
    main()
