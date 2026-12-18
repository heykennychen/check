#!/usr/bin/env python3
"""Log the shared usage meter every few seconds while chat messages are sent. Makes no model call.

Appends to data/chat_meter_log.csv (or --out). Stop with Ctrl-C, or it stops by itself after --minutes.
"""
import argparse
import csv
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "bench"))
import meter  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--every", type=int, default=15, help="seconds between readings")
    ap.add_argument("--minutes", type=int, default=90)
    ap.add_argument("--out", default=os.path.join(HERE, "..", "data", "chat_meter_log.csv"))
    args = ap.parse_args()
    path = args.out
    new = not os.path.exists(path)
    last, stop = None, time.time() + 60 * args.minutes
    with open(path, "a", newline="") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["local_time", "5h_used_percent", "5h_resets_at", "weekly_used_percent", "weekly_resets_at"])
        while time.time() < stop:
            try:
                m = meter.read_meter()
            except Exception as err:  # keep logging through a failed read
                print("read failed:", err, flush=True)
                time.sleep(args.every)
                continue
            now = time.strftime("%Y-%m-%d %H:%M:%S")
            w.writerow([now, m["p5h"], m["r5h"], m["pwk"], m["rwk"]])
            fh.flush()
            if (m["p5h"], m["pwk"]) != last:
                print("%s  5h %s%%  weekly %s%%" % (now, m["p5h"], m["pwk"]), flush=True)
                last = (m["p5h"], m["pwk"])
            time.sleep(args.every)


if __name__ == "__main__":
    main()
