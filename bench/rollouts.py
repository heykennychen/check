"""Parse Codex rollout logs. Only numbers, ids, model names and timestamps are kept."""
import json
import subprocess
from datetime import datetime

FIELDS = ("input_tokens", "cached_input_tokens", "cache_write_input_tokens",
          "output_tokens", "reasoning_output_tokens", "total_tokens")
WINDOWS = {300: "5h", 10080: "wk"}
TOOL_CALLS = ("function_call", "custom_tool_call", "local_shell_call", "web_search_call")


def epoch(ts):
    return datetime.strptime(ts[:19] + "+0000", "%Y-%m-%dT%H:%M:%S%z").timestamp() + float("0" + ts[19:].rstrip("Z") or 0)


def lines(path):
    if path.endswith(".zst"):
        data = subprocess.run(["zstd", "-dcq", path], stdout=subprocess.PIPE, check=True).stdout
    else:
        with open(path, "rb") as fh:
            data = fh.read()
    for raw in data.splitlines():
        try:
            obj = json.loads(raw)
        except ValueError:
            continue  # a live session can have a half-written last line
        if isinstance(obj.get("payload"), dict):
            yield obj


def parse(path):
    """Return (meta, events). Each event is one token_count with real (deduplicated) usage.

    `turn` is the increase in the cumulative counter, not last_token_usage, because Codex
    sometimes writes the same token_count twice.
    """
    meta = {"session": None, "version": None, "turns": 0, "tool_calls": 0, "compactions": 0}
    events, model, effort, tier, prev = [], None, None, None, None
    for obj in lines(path):
        kind, p = obj.get("type"), obj["payload"]
        sub = p.get("type")
        if kind == "session_meta" and meta["session"] is None:
            meta.update(session=p.get("id"), version=p.get("cli_version"))
        elif kind == "turn_context":
            model, effort = p.get("model"), p.get("effort")
            meta["turns"] += 1
        elif kind == "compacted":
            meta["compactions"] += 1
        elif kind == "response_item" and sub in TOOL_CALLS:
            meta["tool_calls"] += 1
        elif sub == "thread_settings_applied":
            tier = (p.get("thread_settings") or {}).get("service_tier")
        elif sub == "token_count":
            info = p.get("info") or {}
            total, last = info.get("total_token_usage"), info.get("last_token_usage")
            if total:
                total = {f: total.get(f) or 0 for f in FIELDS}
                if prev is None or total["total_tokens"] < prev["total_tokens"]:
                    turn = {f: (last or {}).get(f) or 0 for f in FIELDS}
                else:
                    turn = {f: total[f] - prev[f] for f in FIELDS}
                prev = total
            else:
                total = turn = dict.fromkeys(FIELDS, 0)
            limits = p.get("rate_limits") or {}
            ev = {"ts": obj["timestamp"], "t": epoch(obj["timestamp"]), "session": meta["session"],
                  "model": model, "effort": effort, "tier": tier, "turn": turn, "total": total,
                  "limit_id": limits.get("limit_id")}
            for slot in ("primary", "secondary"):
                win = limits.get(slot)
                if win and win.get("window_minutes") in WINDOWS:
                    ev[WINDOWS[win["window_minutes"]]] = (win["used_percent"], win.get("resets_at"))
            events.append(ev)
    return meta, events


def split(usage):
    """(uncached input, cached input, output). Output already includes reasoning."""
    cached = usage["cached_input_tokens"]
    return usage["input_tokens"] - cached, cached, usage["output_tokens"]
