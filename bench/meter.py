"""Read the Codex usage meter through the local app server. Makes no model call."""
import json
import subprocess
import threading


def read_meter(timeout=40):
    """Return {limit_id, plan, p5h, r5h, pwk, rwk}: percents used and reset times."""
    proc = subprocess.Popen(["codex", "app-server"], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    timer = threading.Timer(timeout, proc.kill)
    timer.start()

    def send(obj):
        proc.stdin.write(json.dumps(obj) + "\n")
        proc.stdin.flush()

    try:
        send({"id": 1, "method": "initialize", "params": {
            "clientInfo": {"name": "usage-bench", "version": "1.0"}}})
        for line in proc.stdout:
            msg = json.loads(line)
            if msg.get("id") == 1:
                send({"method": "initialized"})
                send({"id": 2, "method": "account/rateLimits/read", "params": None})
            elif msg.get("id") == 2:
                if "error" in msg:
                    raise RuntimeError("rate limit read failed: %s" % msg["error"].get("message"))
                return _flatten(msg["result"])
        raise RuntimeError("app server closed before returning the meter (timeout?)")
    finally:
        timer.cancel()
        proc.kill()
        proc.wait()


def _flatten(result):
    limits = result.get("rateLimits") or {}
    by_id = result.get("rateLimitsByLimitId") or {}
    limits = by_id.get("codex") or limits
    out = {"limit_id": limits.get("limitId"), "plan": limits.get("planType")}
    for slot in ("primary", "secondary"):
        win = limits.get(slot) or {}
        name = {300: "5h", 10080: "wk"}.get(win.get("windowDurationMins"))
        if name:
            out["p" + name] = win["usedPercent"]
            out["r" + name] = win.get("resetsAt")
    if "p5h" not in out or "pwk" not in out:
        raise RuntimeError("expected 5h and weekly windows, got: %s" % sorted(out))
    return out


if __name__ == "__main__":
    print(json.dumps(read_meter()))
