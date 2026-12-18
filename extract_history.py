#!/usr/bin/env python3
"""Turn local Codex logs into data/history.csv and results/history.md. Uses no allowance.

Session ids are replaced by numbers in order of first use, so the CSV can be shared.
"""
import collections
import csv
import glob
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "bench"))
import rollouts  # noqa: E402

CODEX = os.path.expanduser(os.environ.get("CODEX_HOME", "~/.codex"))
JITTER = 300  # resets_at wobbles by a second or so inside one window


def load():
    by_session = {}
    for path in sorted(glob.glob(os.path.join(CODEX, "*sessions", "**", "rollout-*.jsonl*"), recursive=True)):
        meta, events = rollouts.parse(path)
        key = meta["session"] or path
        if key not in by_session or len(events) > len(by_session[key]):
            by_session[key] = events
    return sorted((e for evs in by_session.values() for e in evs), key=lambda e: e["t"])


def window_instances(events, name):
    """Group snapshots by reset time, tolerating jitter. Yields (reset, events)."""
    groups = []
    seen = sorted({e[name][1] for e in events if e["limit_id"] == "codex" and name in e and e[name][1]})
    canon = {}
    for r in seen:
        if not groups or r - groups[-1] > JITTER:
            groups.append(r)
        canon[r] = groups[-1]
    out = collections.OrderedDict()
    for e in events:
        if e["limit_id"] == "codex" and name in e and e[name][1]:
            out.setdefault(canon[e[name][1]], []).append(e)
    return out.items()


def steps(events, name):
    """Tokens used between consecutive increases of the meter, pooled over all sessions.

    Starts at the first increase seen, because the position inside the first whole-number
    percent is unknown. Late snapshots from parallel sessions are ignored (running maximum).
    """
    high, acc, started, start_t = None, None, False, None
    for e in events:
        pct = e[name][0]
        if high is None:
            high = pct
            acc = collections.defaultdict(lambda: [0, 0, 0])
            continue
        for i, v in enumerate(rollouts.split(e["turn"])):
            acc[(e["model"], e["effort"])][i] += v
        if pct > high:
            if started:
                yield {"points": pct - high, "from": high, "to": pct, "start": start_t,
                       "end": e["ts"], "by_model": {k: list(v) for k, v in acc.items()}}
            started, start_t, high = True, e["ts"], pct
            acc = collections.defaultdict(lambda: [0, 0, 0])


def main():
    events = load()
    alias = {}
    for e in events:
        alias.setdefault(e["session"], "s%04d" % (len(alias) + 1))
    with open(os.path.join(HERE, "data", "history.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["timestamp", "session_id", "model", "effort", "service_tier", "limit_id"]
                   + ["turn_" + f for f in rollouts.FIELDS] + ["cum_" + f for f in rollouts.FIELDS]
                   + ["5h_used_percent", "5h_window_minutes", "5h_resets_at",
                      "weekly_used_percent", "weekly_window_minutes", "weekly_resets_at"])
        for e in events:
            a, b = e.get("5h"), e.get("wk")
            w.writerow([e["ts"], alias[e["session"]], e["model"], e["effort"], e["tier"], e["limit_id"]]
                       + [e["turn"][f] for f in rollouts.FIELDS] + [e["total"][f] for f in rollouts.FIELDS]
                       + ([a[0], 300, a[1]] if a else [""] * 3) + ([b[0], 10080, b[1]] if b else [""] * 3))

    md = ["# Codex usage history (from local logs)", "",
          "%d usage events, %s to %s (UTC). Output includes reasoning." % (len(events), events[0]["ts"][:10], events[-1]["ts"][:10]), ""]
    for name, label in (("5h", "5-hour"), ("wk", "Weekly")):
        all_steps = [s for _, evs in window_instances(events, name) for s in steps(evs, name)]
        groups, flags = collections.defaultdict(list), []
        for s in all_steps:
            tot = sum(sum(v) for v in s["by_model"].values())
            (model, effort), top = max(s["by_model"].items(), key=lambda kv: sum(kv[1]))
            s["tokens"], s["pure"] = tot, tot > 0 and sum(top) >= 0.9 * tot
            s["split"] = [sum(v[i] for v in s["by_model"].values()) for i in range(3)]
            groups[(model, effort) if s["pure"] else ("mixed", "")].append(s)
        md += ["## %s meter" % label, "",
               "| Month | Model | Effort | Points | Tokens per 1% | Uncached in | Cached in | Output | Median step |",
               "|---|---|---|---:|---:|---:|---:|---:|---:|"]
        rows = collections.defaultdict(list)
        for key, ss in groups.items():
            typical = statistics.median(s["tokens"] / s["points"] for s in ss)
            for s in ss:
                rows[(s["end"][:7],) + key].append(s)
                if s["points"] >= 2 and s["tokens"] / s["points"] < 0.25 * typical:
                    flags.append((s, key))
        for key, ss in sorted(rows.items(), key=str):
            pts = sum(s["points"] for s in ss)
            parts = [sum(s["split"][i] for s in ss) / pts for i in range(3)]
            md.append("| %s | %s | %s | %d | %s | %s | %s | %s | %s |" % (
                key[0], key[1], key[2], pts, *("{:,.0f}".format(x) for x in [sum(parts)] + parts),
                "{:,.0f}".format(statistics.median(s["tokens"] / s["points"] for s in ss))))
        md += ["", "Jumps of 2+ points with under a quarter of the typical logged tokens "
               "(likely use outside these logs): %d" % len(flags), ""]
        md += ["- %s: %d%% to %d%%, %s tokens logged (%s)" % (
            s["end"][:16], s["from"], s["to"], "{:,}".format(s["tokens"]), k[0]) for s, k in flags]
        md.append("")
    with open(os.path.join(HERE, "results", "history.md"), "w") as fh:
        fh.write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
