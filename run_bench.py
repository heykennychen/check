#!/usr/bin/env python3
"""Phase 2: run fixed Codex tasks and record tokens against the usage meter.

Example (two configurations, alternating A B A B in blocks of 3 runs):
  python3 run_bench.py --config T2:gpt-6.3-astra:medium --config T2:gpt-6.2-astra:medium \\
      --reps 12 --block 3 --max-5h 20 --max-weekly 5

--max-5h and --max-weekly are meter points this batch may spend. It stops when either is reached.
"""
import argparse
import csv
import glob
import hashlib
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BENCH = os.path.join(HERE, "bench")
FIXTURE = os.path.join(BENCH, "fixture")
sys.path.insert(0, BENCH)
import meter  # noqa: E402
import rollouts  # noqa: E402

CODEX = os.path.expanduser(os.environ.get("CODEX_HOME", "~/.codex"))
RUNS = os.path.join(HERE, "data", "runs.csv")
SETTLE = 5  # seconds before reading the meter after a run
LONG_SETTLE = 60  # wait before switching configuration, so late charges stay with the right one
OUTSIDE = 3  # points gained between runs that are too many to be a late charge
JITTER = 300
COLUMNS = ["batch", "block", "start", "end", "task", "model", "effort", "service_tier", "codex_version", "plan",
           "fixture_commit", "global_agents_sha", "sessions", "uncached_in", "cached_in",
           "cache_write_in", "output", "reasoning", "total_tokens", "cache_hit_rate", "requests",
           "turns", "tool_calls", "5h_before", "5h_after", "5h_resets_at", "weekly_before",
           "weekly_after", "weekly_resets_at", "idle_drift_5h", "idle_drift_weekly", "exit_code", "task_ok", "valid", "note"]


def sh(*cmd, **kw):
    return subprocess.run(cmd, check=True, stdout=subprocess.PIPE, text=True, **kw).stdout.strip()


def reset_fixture(commit):
    sh("git", "-C", FIXTURE, "reset", "-q", "--hard", commit)
    sh("git", "-C", FIXTURE, "clean", "-fdxq")


def rollout_sizes():
    paths = glob.glob(os.path.join(CODEX, "sessions", "**", "rollout-*.jsonl"), recursive=True)
    return {p: os.path.getsize(p) for p in paths}


def session_cwd(path):
    for obj in rollouts.lines(path):
        if obj.get("type") == "session_meta":
            return obj["payload"].get("cwd") or ""
    return ""


def task_ok(task, env):
    if task == "T1":
        return os.path.exists(os.path.join(FIXTURE, "NOTES.md"))
    if task == "T2":
        changed = sh("git", "-C", FIXTURE, "status", "--porcelain", "--", "tests", "pytest.ini")
        done = subprocess.run(["pytest", "-q"], cwd=FIXTURE, env=env, stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL)
        return not changed and done.returncode == 0
    return True


def one_run(task, model, effort, info, env, timeout, prev_after):
    reset_fixture(info["commit"])
    with open(os.path.join(BENCH, "prompts", task + ".txt")) as fh:
        prompt = fh.read().strip()
    known = rollout_sizes()
    before = meter.read_meter()
    # Start from the previous run's reading, so a charge that posted late is still counted.
    base, drift = dict(before), {"5h": "", "wk": ""}
    if prev_after:
        for k in drift:
            drift[k] = before["p" + k] - prev_after["p" + k]
            moved = prev_after["p" + k] > 0 and abs((before["r" + k] or 0) - (prev_after["r" + k] or 0)) > JITTER
            if 0 < drift[k] < OUTSIDE and not moved:
                base["p" + k] = prev_after["p" + k]
    start = time.time()
    # User config is skipped so later changes to it cannot alter the test.
    cmd = ["codex", "exec", "--ignore-user-config", "-s", "workspace-write", "-C", FIXTURE,
           "-m", model, "-c", 'model_reasoning_effort="%s"' % effort, "--json", prompt]
    try:
        code = subprocess.run(cmd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL, timeout=timeout).returncode
    except subprocess.TimeoutExpired:
        code = "timeout"
    end = time.time()
    time.sleep(SETTLE)
    after = meter.read_meter()

    notes, mine = [], []
    for path, size in rollout_sizes().items():
        if known.get(path) == size:
            continue
        if path not in known and os.path.realpath(session_cwd(path)) == os.path.realpath(FIXTURE):
            mine.append(rollouts.parse(path))
        else:
            notes.append("another Codex session was active")
    events = [e for _, evs in mine for e in evs]
    used = {f: sum(e["turn"][f] for e in events) for f in rollouts.FIELDS}
    uncached, cached, output = rollouts.split(used)
    if not used["total_tokens"]:
        notes.append("no token data")
    if code != 0:
        notes.append("codex exit %s" % code)
    if {(e["model"], e["effort"]) for e in events} - {(model, effort)}:
        notes.append("unexpected model or effort")
    tiers = {e["tier"] or "unset" for e in events}
    if tiers - {"default", "unset"}:
        notes.append("non-default service tier")
    for key, label in (("5h", "5h"), ("wk", "weekly")):
        a, b = before["r" + key], after["r" + key]
        # An unused window reports a reset time that moves with the clock, so 0% is not a crossing.
        if before["p" + key] > 0 and a and b and abs(a - b) > JITTER or after["p" + key] < before["p" + key]:
            notes.append("%s window reset mid-run" % label)
    stamp = lambda t: time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))  # noqa: E731
    row = {"start": stamp(start), "end": stamp(end), "task": task, "model": model, "effort": effort,
           "service_tier": "/".join(sorted(tiers)), "codex_version": info["version"], "plan": after["plan"], "fixture_commit": info["commit"],
           "global_agents_sha": info["agents"], "sessions": len(mine), "uncached_in": uncached,
           "cached_in": cached, "cache_write_in": used["cache_write_input_tokens"], "output": output,
           "reasoning": used["reasoning_output_tokens"], "total_tokens": used["total_tokens"],
           "cache_hit_rate": round(cached / used["input_tokens"], 4) if used["input_tokens"] else "",
           "requests": sum(1 for e in events if e["turn"]["total_tokens"]),
           "turns": sum(m["turns"] for m, _ in mine), "tool_calls": sum(m["tool_calls"] for m, _ in mine),
           "5h_before": base["p5h"], "5h_after": after["p5h"], "5h_resets_at": after["r5h"],
           "weekly_before": base["pwk"], "weekly_after": after["pwk"], "weekly_resets_at": after["rwk"],
           "idle_drift_5h": drift["5h"], "idle_drift_weekly": drift["wk"], "exit_code": code, "task_ok": task_ok(task, env),
           "valid": not notes, "note": "; ".join(sorted(set(notes)))}
    return row, before, after


def append(row):
    new = not os.path.exists(RUNS)
    with open(RUNS, "a", newline="") as fh:
        w = csv.DictWriter(fh, COLUMNS)
        if new:
            w.writeheader()
        w.writerow(row)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", action="append", required=True, metavar="TASK:MODEL:EFFORT")
    ap.add_argument("--reps", type=int, required=True, help="runs per configuration")
    ap.add_argument("--block", type=int, default=1, help="consecutive runs before switching configuration")
    ap.add_argument("--max-5h", type=int, required=True, help="5-hour meter points to spend at most")
    ap.add_argument("--max-weekly", type=int, required=True, help="weekly meter points to spend at most")
    ap.add_argument("--timeout", type=int, default=900, help="seconds per run")
    ap.add_argument("--dry-run", action="store_true", help="check setup and print the order; no model calls")
    args = ap.parse_args()
    configs = [tuple(c.split(":")) for c in args.config]
    for c in configs:
        if len(c) != 3 or not os.path.exists(os.path.join(BENCH, "prompts", c[0] + ".txt")):
            ap.error("bad --config %s" % ":".join(c))
    if args.reps < 1 or args.block < 1:
        ap.error("--reps and --block must be at least 1")

    order, left, block = [], {i: args.reps for i in range(len(configs))}, 0
    while any(left.values()):
        for i, c in enumerate(configs):
            n = min(args.block, left[i])
            order += [(block, c)] * n
            left[i] -= n
            block += n > 0

    with open(os.path.join(BENCH, "FIXTURE_COMMIT")) as fh:
        commit = fh.read().strip()
    agents = os.path.join(CODEX, "AGENTS.md")
    digest = hashlib.sha256(open(agents, "rb").read()).hexdigest()[:12] if os.path.exists(agents) else ""
    info = {"commit": commit, "version": sh("codex", "--version").split()[-1], "agents": digest}
    env = dict(os.environ, PATH=os.path.join(BENCH, ".venv", "bin") + os.pathsep + os.environ["PATH"])
    reset_fixture(commit)
    first = meter.read_meter()
    print("Meter now: 5h %s%%, weekly %s%%. Codex %s." % (first["p5h"], first["pwk"], info["version"]))
    print("Nothing else may use this allowance during the batch: no ChatGPT, voice, images or other Codex.")
    if args.dry_run:
        for b, c in order:
            print("block %d  %s" % (b, ":".join(c)))
        return

    batch = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    prev, spent = None, {"5h": 0, "wk": 0}
    for n, (b, (task, model, effort)) in enumerate(order, 1):
        row, before, after = one_run(task, model, effort, info, env, args.timeout, prev)
        row.update(batch=batch, block=b)
        def total(k, now):
            # Counted from the previous reading, so use between runs is included.
            last = (prev or before)["p" + k]
            return spent[k] + (now["p" + k] - last if now["p" + k] >= last else now["p" + k])

        over = total("5h", after) >= args.max_5h or total("wk", after) >= args.max_weekly
        full = max(after["p5h"], after["pwk"]) >= 97
        if over or full or n == len(order) or order[n][0] != b:
            time.sleep(LONG_SETTLE)
            late = meter.read_meter()
            if all(late["p" + k] >= after["p" + k] for k in spent):
                after = late
                row.update({"5h_after": late["p5h"], "weekly_after": late["pwk"]})
        append(row)
        spent = {k: total(k, after) for k in spent}
        prev = after
        print("%d/%d %s %s %s: %s tokens, 5h %s->%s, weekly %s->%s%s" % (
            n, len(order), task, model, effort, "{:,}".format(row["total_tokens"]), row["5h_before"],
            row["5h_after"], row["weekly_before"], row["weekly_after"],
            "" if row["valid"] else "  INVALID: " + row["note"]), flush=True)
        if any(d != "" and d >= OUTSIDE for d in (row["idle_drift_5h"], row["idle_drift_weekly"])):
            print("  WARNING: the meter jumped between runs (5h %s, weekly %s). Something else is using it; those "
                  "points are excluded." % (row["idle_drift_5h"], row["idle_drift_weekly"]))
        if spent["5h"] >= args.max_5h or spent["wk"] >= args.max_weekly:
            print("Budget reached: %d 5h points, %d weekly points." % (spent["5h"], spent["wk"]))
            break
        if max(after["p5h"], after["pwk"]) >= 97:
            print("Stopping: a meter is nearly full.")
            break
        if row["total_tokens"] == 0:
            print("Stopping: the run recorded no tokens.")
            break
    reset_fixture(commit)


if __name__ == "__main__":
    main()
