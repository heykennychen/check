# Codex and ChatGPT usage-meter testing

In December 2026 OpenAI merged ChatGPT's Chat and Work allowances with Codex into one shared plan allowance. Many users said their usage drained faster afterwards. This project measures how many tokens move the Codex 5-hour and weekly meters by 1%, before and after the merge, on one ChatGPT Plus account (mine). It also checks what chat messages cost and which tools each chat mode can use.

## Results in brief

Measured Dec 17–18, 2026, with Codex CLI 0.177.4. Full write-up: [REPORT.md](REPORT.md).

- **The merge did not change what Codex costs.** The same 264 fixed runs used 54 points of the 5-hour meter and 9 weekly points both before and after. Someone reported a 51% drop in tokens per point on GPT-6.3 Astra which was not reproduced here. 
- **GPT-6.3 Astra goes about 2.8 times as far as GPT-6.2 Astra** on a coding task. It gets about 1.7 times as many tokens per 1% and uses about 39% fewer tokens.
- **Uncached input is what's expensive.** It costs at least 10 times as much per token as cached input. Resuming an idle session cost about 6 times as much per token as continuing a warm one. 
- **Chat was cheap on this account.** Instant cost nothing, even with a long file, search, Python and an image. Thinking messages cost about 0.25–1.2% of the 5-hour meter each. Others report 9–24% per answer, and that did not reproduce here.
- **Instant can't use the Work tools but quietly substitutes free ones.** Asked for slides, it wrote a .pptx with Python. Asked to use the browser, it ran a web search and guessed the page heading. Thinking used the real slides tool and browser.
- **In Codex, the reasoning level doesn't change the tools,** only the instructions at ultra and persistent ([results/codex_tools_by_effort.md](results/codex_tools_by_effort.md)).

| Coding task, medium effort | Tokens per 1% of the 5-hour meter | % of the 5-hour meter per run, before → after |
|---|---:|---:|
| GPT-6.2 Sol | about 287,000 | 0.26 → 0.26 |
| GPT-6.3 Astra | about 103,000 | 0.42 → 0.40 |
| GPT-6.2 Astra | about 60,000 | 1.20 → 1.12 |

**Limits:**
- This is one account, and accounts may be in different rollout stages.
- The meter only reports whole percents, so changes under about 20–40% could be hidden.
- Not tested: chats with many turns, screenshots, project sources and deep research. Refer to point 3 above for why these things might take up more usage than expected. 

## Layout

| Path | What it is |
|---|---|
| `REPORT.md` | The full results |
| `results/` | Detailed results: `pre_merge.md`, `post_merge.md`, `merge_reset.md`, `history.md` (logs back to August), `codex_tools_by_effort.md` and `others_reports.md` (what others measured) |
| `data/` | Raw numbers: `runs.csv` (each benchmark run) and `chat_meter_log.csv` |
| `run_bench.py` | Runs fixed Codex tasks and appends to `data/runs.csv`. **It spends allowance** |
| `baseline.sh` | The exact batches used for the before and after runs |
| `analyze.py` | Turns `data/runs.csv` into a results table |
| `extract_history.py` | Rebuilds `results/history.md` from `~/.codex/sessions`, plus a per-event `data/history.csv` that stays local (git ignores it). Uses no allowance |
| `bench/` | Meter reader (`meter.py`, which makes no model call), log parser (`rollouts.py`), task prompts and the test repo source (`fixture_src/`) |
| `chat/` | Chat test instructions and results (`long_chat_test.md`, `tool_probe.md`), the meter logger and the synthetic document |
| `tests/` | Offline tests of how runs are matched to meter changes |

## Rerunning the Codex benchmark

Needs Codex CLI signed in with ChatGPT, Python 3, `zstd`, and `uv`, or any way to install pytest.

1. Set up once:
   - `uv venv bench/.venv --python 3.12 && uv pip install --python bench/.venv pytest==8.4.2`
   - `bench/setup_fixture.sh` rebuilds the test repo at the pinned commit `649173363bf5…` and checks the id.
2. Check that nothing else is using the allowance: no ChatGPT Thinking, Work, voice or images, and no Codex on other devices. Start with the 5-hour meter near 0% and at least 12 weekly points free.
3. Use the same Codex version if you can (0.177.4). If not, note the change. The global `~/.codex/AGENTS.md` loads into every run, and its hash is recorded. The original runs used a version with hash `db126fecd7e7`.
4. Run a 3-run pilot, then the batches. The pilot:
   `python3 run_bench.py --config T0:gpt-6.2-sol:medium --config T1:gpt-6.2-sol:medium --config T2:gpt-6.2-sol:medium --reps 1 --max-5h 10 --max-weekly 3`
   Then `caffeinate -i ./baseline.sh`. Each batch stops at its own budget, 59 five-hour points and 12 weekly points in total.
5. Analyze only the new runs: `python3 analyze.py --since <UTC start, e.g. 2027-01-01T00:00:00Z> --out results/<name>.md`.

**How the runner works:**
- **Before each run,** it resets the test repo.
- **Around each run,** it reads the meter before and after. It counts tokens only from new Codex logs whose working folder is the test repo.
- **Validity:** a run is marked invalid if any other Codex session wrote to its logs, a window reset during the run, or a non-default speed tier was used.
- **Late charges:** small meter changes between runs are credited to the previous run. Bigger jumps are excluded.
- **Checks:** `python3 tests/test_run_bench.py` tests this matching offline.

## Rerunning the chat tests

These need a person to send the messages. Follow `chat/long_chat_test.md` and `chat/tool_probe.md`. Run `python3 chat/watch_meter.py --out data/<name>.csv` alongside to log the meter every 15 seconds.
