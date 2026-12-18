"""Offline tests of how run_bench.py attributes meter changes to runs. No model calls, no meter reads.

Run with: python3 tests/test_run_bench.py   (or pytest)
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import run_bench as rb  # noqa: E402


class _Done:
    returncode = 0


rb.reset_fixture = lambda commit: None
rb.rollout_sizes = lambda: {}
rb.task_ok = lambda *a: True
rb.time.sleep = lambda s: None
rb.subprocess.run = lambda *a, **k: _Done()


def M(p5h, wk=74, r5h=1_000_000, rwk=9_000_000):
    return {"plan": "plus", "p5h": p5h, "r5h": r5h, "pwk": wk, "rwk": rwk}


def run(prev, before, after):
    readings = iter([before, after])
    rb.meter.read_meter = lambda: next(readings)
    return rb.one_run("T0", "m", "medium", {"commit": "c", "version": "v", "agents": ""}, {}, 9, prev)[0]


def test_first_run_uses_its_own_reading():
    assert run(None, M(0), M(1))["5h_before"] == 0


def test_late_charge_is_carried_to_the_previous_run_reading():
    assert run(M(10), M(11), M(12))["5h_before"] == 10


def test_late_weekly_charge_is_carried():
    assert run(M(10, 74), M(10, 75), M(11, 75))["weekly_before"] == 74


def test_big_jump_between_runs_is_not_counted():
    assert run(M(10), M(22), M(23))["5h_before"] == 22


def test_window_reset_between_runs_starts_fresh():
    assert run(M(90), M(0, r5h=1_018_000), M(1, r5h=1_018_000))["5h_before"] == 0


def test_reset_time_jitter_is_tolerated():
    row = run(M(50), M(50), M(51, r5h=1_000_002))
    assert row["5h_before"] == 50 and "reset" not in row["note"]


def test_reset_during_a_run_marks_it_invalid():
    row = run(M(50), M(50), M(1, r5h=1_018_000))
    assert "window reset mid-run" in row["note"] and not row["valid"]


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_")]
    for name, fn in tests:
        fn()
        print("PASS", name)
    print("%d passed" % len(tests))
