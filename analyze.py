#!/usr/bin/env python3
"""Summarize data/runs.csv into a markdown table. --out is required, so hand-written results are never overwritten."""
import argparse
import collections
import csv
import math
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
METERS = (("5h", "5-hour"), ("weekly", "Weekly"))
TOKENS = ("uncached_in", "cached_in", "output")


def solve(rows, ys):
    """Least squares through the origin. Returns None if the inputs cannot be separated."""
    k = len(rows[0])
    scale = [math.sqrt(sum(r[i] ** 2 for r in rows)) or 1 for i in range(k)]
    x = [[r[i] / scale[i] for i in range(k)] for r in rows]
    m = [[sum(r[i] * r[j] for r in x) for j in range(k)] + [sum(r[i] * y for r, y in zip(x, ys))] for i in range(k)]
    for c in range(k):
        p = max(range(c, k), key=lambda r: abs(m[r][c]))
        if abs(m[p][c]) < 1e-3:
            return None
        m[c], m[p] = m[p], m[c]
        for r in range(k):
            if r != c:
                f = m[r][c] / m[c][c]
                m[r] = [a - f * b for a, b in zip(m[r], m[c])]
    return [m[i][k] / m[i][i] / scale[i] for i in range(k)]


def num(x, d=0):
    return "{:,.{}f}".format(x, d)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--runs", default=os.path.join(HERE, "data", "runs.csv"))
    ap.add_argument("--since", default="", help="only runs starting at or after this UTC time")
    ap.add_argument("--until", default="9999", help="only runs starting before this UTC time")
    ap.add_argument("--out", required=True, help="markdown file to write, e.g. results/new_run.md")
    args = ap.parse_args()
    with open(args.runs) as fh:
        runs = [r for r in csv.DictReader(fh) if args.since <= r["start"] < args.until]
    valid = [r for r in runs if r["valid"] == "True"]
    if not valid:
        raise SystemExit("no valid runs to analyze")
    for r in valid:
        for f in TOKENS + ("total_tokens", "requests", "tool_calls", "reasoning"):
            r[f] = int(r[f])
        for m, _ in METERS:
            r["d_" + m] = float(r[m + "_after"]) - float(r[m + "_before"])
    groups = collections.defaultdict(list)
    for r in valid:
        groups[(r["task"], r["model"], r["effort"])].append(r)
    uniq = lambda f: ", ".join(sorted({r[f] for r in valid}))  # noqa: E731

    md = ["# Codex usage benchmark results", "",
          "- Runs: %d valid of %d, %s to %s" % (len(valid), len(runs), valid[0]["start"], valid[-1]["end"]),
          "- Codex version: %s. Plan: %s. Fixture commit: `%s`" % (uniq("codex_version"), uniq("plan"), uniq("fixture_commit")),
          "- Global AGENTS.md hash: %s" % (uniq("global_agents_sha") or "none"), ""]
    best = []
    for m, label in METERS:
        md += ["## %s meter" % label, "",
               "| Task | Model | Effort | Runs | Points | % per run | Tokens per 1% | Plausible range | Uncached | Cached | Output |",
               "|---|---|---|---:|---:|---:|---:|---|---:|---:|---:|"]
        for (task, model, effort), rs in sorted(groups.items()):
            pts, tok, n = sum(r["d_" + m] for r in rs), sum(r["total_tokens"] for r in rs), len(rs)
            # Each block of consecutive runs is off by under one point at its edges, from rounding.
            blocks = len({(r["batch"], r["block"]) for r in rs})
            err = math.sqrt(blocks)
            head = "| %s | %s | %s | %d | %d | %s | " % (task, model, effort, n, pts, num(pts / n, 2))
            if pts <= 0:
                md.append(head + "over %s | not measurable yet | | | |" % num(tok))
                continue
            high = num(tok / (pts - err)) if pts > err else "unbounded"
            md.append(head + "%s | %s to %s | %s | %s | %s |" % (
                num(tok / pts), num(tok / (pts + err)), high, *(num(sum(r[f] for r in rs) / pts) for f in TOKENS)))
            if m == "5h":
                best.append((task, model, effort, tok / pts, pts))
        md.append("")
    md += ["## Run details (mean, with standard deviation)", "",
           "| Task | Model | Effort | Tokens per run | Requests | Tool calls | Cache hits | Task passed |",
           "|---|---|---|---:|---:|---:|---:|---:|"]
    for (task, model, effort), rs in sorted(groups.items()):
        cell = lambda f, d=0: "%s (%s)" % (num(statistics.mean(r[f] for r in rs), d),  # noqa: E731
                                           num(statistics.stdev(r[f] for r in rs), d) if len(rs) > 1 else "-")
        hit = sum(r["cached_in"] for r in rs) / max(1, sum(r["cached_in"] + r["uncached_in"] for r in rs))
        md.append("| %s | %s | %s | %s | %s | %s | %d%% | %d/%d |" % (
            task, model, effort, cell("total_tokens"), cell("requests", 1), cell("tool_calls", 1),
            round(100 * hit), sum(r["task_ok"] == "True" for r in rs), len(rs)))
    md += ["", "## Estimated cost by token type (5-hour points per million tokens)", "",
           "Rough only: whole-percent readings can shift these weights a lot. Compare tokens per 1% first.", ""]
    models = collections.defaultdict(list)
    for r in valid:
        models[(r["model"], r["effort"])].append(r)
    for (model, effort), rs in sorted(models.items()):
        fit = solve([[r[f] for f in TOKENS] for r in rs], [r["d_5h"] for r in rs]) if len(rs) >= 8 else None
        if not fit or sum(r["d_5h"] for r in rs) < 10:
            md.append("- %s %s: not enough varied data to estimate." % (model, effort))
        elif min(fit) < 0:
            md.append("- %s %s: the fit gave a negative weight, so it is not reliable." % (model, effort))
        else:
            a, b, c = (x * 1e6 for x in fit)
            md.append("- %s %s: uncached input %s, cached input %s, output %s%s" % (
                model, effort, num(a, 2), num(b, 2), num(c, 2),
                ". Cached input costs about %d%% of uncached." % round(100 * b / a) if a else ""))
    md += ["", "## Summary", ""]
    for task, model, effort, per, pts in best:
        md.append("- %s on %s (%s): about %s tokens per 1%% of the 5-hour meter%s." % (
            task, model, effort, num(per), "" if pts >= 10 else ", from only %d points, so treat it as rough" % pts))
    md += ["", "The meter reports whole percents, so the plausible range covers rounding only, not other use of the account.", ""]
    with open(args.out, "w") as fh:
        fh.write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
