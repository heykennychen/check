# Codex usage before and after the ChatGPT usage merge

One ChatGPT Plus account, Codex CLI 0.177.4, Dec 17–18, 2026. Treat these figures as a careful sample from one account, not a general rule.

## Bottom line

- **The merge did not change what Codex costs.** The same 264 test runs used 54 points of the 5-hour meter and 9 of the weekly meter both before and after.
- **The reported drop of about 51% did not show up** on GPT-6.3 Astra, the model that report was about.
- **GPT-6.3 Astra goes about 2.8 times as far as GPT-6.2 Astra** on a coding task, so the "3x" claim roughly holds.
- **Uncached input is the expensive part.** Resuming an old session got about 6 times fewer tokens per point than continuing a warm one.
- **Chat was cheap on this account:** Instant cost nothing, and Thinking messages cost about 0.25–1.2% of the 5-hour meter each, far below the 9–24% per answer some people report.
- **Instant can't use the Work tools but quietly substitutes free ones:** Python instead of the slides tool, web search instead of the browser.

## Cost of a run, before and after

Percent of the 5-hour meter per run, medium effort. The range allows for whole-percent rounding only.

| Task | Model | Before | After | After / before | Range |
|---|---|---:|---:|---:|---|
| Coding | GPT-6.3 Astra | 0.42% | 0.40% | 0.95 | 0.57 to 1.58 |
| Coding | GPT-6.2 Astra | 1.20% | 1.12% | 0.94 | 0.76 to 1.15 |
| Coding | GPT-6.2 Sol | 0.26% | 0.26% | 1.00 | 0.50 to 1.99 |
| Reading two files | GPT-6.2 Sol | 0.29% | 0.29% | 1.00 | 0.55 to 1.83 |
| No tools | GPT-6.3 Astra | 0.25% | 0.20% | 0.80 | 0.40 to 1.51 |
| No tools | GPT-6.2 Astra | 0.43% | 0.50% | 1.17 | 0.75 to 1.83 |

A 51% cut in tokens per point would make each run cost about twice as much (an after/before ratio near 2). Every range here stays below that except the two cheapest Sol tasks, whose ranges are wide because they moved only 8–9 points.

## How far 1% goes

Tokens per 1% of the 5-hour meter on the coding task, before and after combined.

| Model | Tokens per 1% | Tokens per run | Coding runs per full 5-hour window |
|---|---:|---:|---:|
| GPT-6.2 Sol | about 287,000 | about 74,000 | about 390 |
| GPT-6.3 Astra | about 103,000 | about 42,200 | about 245 |
| GPT-6.2 Astra | about 60,000 | about 69,000 | about 86 |

- **Why 6.3 Astra beats 6.2 Astra by about 2.8 times:** it gets about 1.7 times as many tokens per 1%, and it uses about 39% fewer tokens for the same task.
- **Weekly against 5-hour:** both test sessions moved the 5-hour meter 6 points for every weekly point, so a full week holds roughly six full 5-hour windows.

## Cached and uncached input

From an everyday GPT-6.1 Sol session (high effort) on the same account on Dec 17, not one of the benchmark runs.

| Situation | Tokens | 5-hour points | Tokens per 1% |
|---|---:|---:|---:|
| Resuming an old session, about half uncached | 0.53M | about 7 | about 76,000 |
| Continuing, about 99% cached | 6.85M | about 15 | about 457,000 |

Splitting that by token type, uncached input looks at least 10 times as expensive per token as cached input. This happened before the reset, so it is probably not new with the merge. In practice, start a fresh session for a new task instead of resuming a long one that has been idle.

## Other observations

- **The merge reset both meters** at 4:59 PM EST on Dec 17. The weekly went from 84% to 0%, a day before its scheduled reset.
- **Work mode was already on the Codex meter before the merge.** About 46M tokens on Dec 15–16, likely from Work mode, moved the weekly meter about 30 points.
- **Chat:** six short messages across Instant, Thinking medium and Thinking high used under 2 points in total.

## Chat follow-up (Dec 18)

These tests followed claims in other people's reports. The details are in `chat/long_chat_test.md`, `chat/tool_probe.md` and `results/others_reports.md`.

| Test | Messages | 5-hour points | Weekly points |
|---|---:|---:|---:|
| Instant, questions about a 72K-character text file | 3 | 0 (the window never started) | 0 |
| GPT-6.2 Sol medium, same file, follow-ups in one chat | 4 | 1 | 1 (rounding) |
| GPT-6.2 Sol high, one long proof | 1 | 1 or less | 0 |
| Instant, five tool probes | 5 | 0 | 0 |
| GPT-6.2 Sol medium, the same five probes | 5 | 6 | 1 |

- **Instant cost nothing,** including a long file, web search, Python and an image.
- **Thinking messages cost about 0.25–1.2 points each,** even with tools. No message came near the 9–24% per answer others report.
- **Instant doesn't get the Work tools, but works around them.** Asked for slides, it wrote a .pptx with Python. Asked to use the browser, it used web search and gave the page title as the "heading". Thinking used the real slides tool and the real browser, which correctly reported that example.com has no heading.
- **Not tested:** chats that are long in turns rather than one file, uploaded images or screenshots, project sources, and deep research.

## How it was measured

- A fixed test repo and fixed prompts were run through `codex exec`. Each run's token counts came from Codex's local logs, and the meter was read through Codex's app server, which makes no model call.
- Runs alternated between models in blocks of 5 to 10, with each batch stopping at a fixed meter budget. Late charges were counted, and any run with other activity on the account was excluded. None was.
- The post-merge rerun used the same Codex version, test repo, prompts, budgets and global AGENTS.md.
- **Main limit:** the meter only shows whole percents, so changes smaller than about 20–40% (depending on the row) could be hidden.

Details are in `results/`: `pre_merge.md`, `post_merge.md` (after, plus the first chat check), `merge_reset.md` (the reset) and `history.md` (logs back to August). The raw numbers are in `data/`. Rerun steps are in `README.md`.
