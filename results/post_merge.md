# Codex usage benchmark: after the merge (Dec 17, 2026, 10:03 to 11:13 PM EST)

**Account state:** merged. The usage page said agentic usage and chat limits are "unified in a single plan allowance". Same Codex version, fixture, prompts, caps and global AGENTS.md as the pre-merge baseline (`pre_merge.md`).

## Before and after

| Task | Model | Before: % per run | After: % per run | After / before | Plausible range |
|---|---|---:|---:|---:|---|
| Coding (T2) | GPT-6.3 Astra | 0.42 | 0.40 | 0.95 | 0.57 to 1.58 |
| Coding (T2) | GPT-6.2 Astra | 1.20 | 1.12 | 0.94 | 0.76 to 1.15 |
| Coding (T2) | GPT-6.2 Sol | 0.26 | 0.26 | 1.00 | 0.50 to 1.99 |
| Reading (T1) | GPT-6.2 Sol | 0.29 | 0.29 | 1.00 | 0.55 to 1.83 |
| No tools (T0) | GPT-6.3 Astra | 0.25 | 0.20 | 0.80 | 0.40 to 1.51 |
| No tools (T0) | GPT-6.2 Astra | 0.43 | 0.50 | 1.17 | 0.75 to 1.83 |

Percentages are of the 5-hour meter. The range allows for whole-percent rounding only.

- **No change found.** All six runs together moved the 5-hour meter 54 points before and 54 after, and the weekly meter 9 before and 9 after, for nearly the same tokens (6.27M and 6.32M).
- **The GitHub report's drop is ruled out here** for GPT-6.3 Astra coding: about 51% fewer tokens per point would roughly double the % per run, well above the range.
- **Same work both times:** tokens per run and cache hits (75–95%) match closely, and 264 of 264 runs were valid and passed.
- **What this does not cover:** chat now draws on the same allowance, so Codex goes as far as before only if you don't also chat. Small changes (under about 20–40%, depending on the row) would be hidden by rounding.

## Chat check (Dec 17, 11:17 to 11:27 PM EST)

Six short ChatGPT messages, two prompts (a counting question and a short proof) each sent once with Instant, Thinking medium and Thinking high. No code was run. Codex was idle (no new logs).

| Point | 5-hour meter | Weekly meter |
|---|---:|---:|
| Before | 54% | 21% |
| After the 3 counting messages | 55% | 21% |
| After the 3 proof messages | 55% | 21% |

All six together used under 2 points, so roughly 0.3% or less of the 5-hour meter per short message, similar to the cheapest Codex test. Too few to separate the modes. Long conversations, long thinking, and uploaded files were not tested.

- Runs: 133 valid of 133, 2026-12-18T03:03:19Z to 2026-12-18T04:12:39Z
- Codex version: 0.177.4. Plan: plus. Fixture commit: `649173363bf52bb3b7a63c2de84f6d519b48c36c`
- Global AGENTS.md hash: db126fecd7e7

## 5-hour meter

| Task | Model | Effort | Runs | Points | % per run | Tokens per 1% | Plausible range | Uncached | Cached | Output |
|---|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| T0 | gpt-6.2-astra | medium | 14 | 7 | 0.50 | 30,828 | 25,647 to 38,633 | 3,442 | 26,862 | 524 |
| T0 | gpt-6.2-sol | medium | 1 | 0 | 0.00 | over 15,423 | not measurable yet | | | |
| T0 | gpt-6.3-astra | medium | 20 | 4 | 0.20 | 66,934 | 49,450 to 103,541 | 15,633 | 50,432 | 869 |
| T1 | gpt-6.2-sol | medium | 31 | 9 | 0.29 | 178,549 | 137,985 to 252,892 | 18,115 | 159,129 | 1,305 |
| T2 | gpt-6.2-astra | medium | 16 | 18 | 1.12 | 61,858 | 55,673 to 69,591 | 3,198 | 58,352 | 308 |
| T2 | gpt-6.2-sol | medium | 31 | 8 | 0.26 | 283,195 | 212,814 to 423,133 | 18,312 | 262,998 | 1,885 |
| T2 | gpt-6.3-astra | medium | 20 | 8 | 0.40 | 104,610 | 83,688 to 139,480 | 12,154 | 91,675 | 782 |

## Weekly meter

| Task | Model | Effort | Runs | Points | % per run | Tokens per 1% | Plausible range | Uncached | Cached | Output |
|---|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| T0 | gpt-6.2-astra | medium | 14 | 2 | 0.14 | 107,898 | 63,205 to 368,387 | 12,048 | 94,016 | 1,834 |
| T0 | gpt-6.2-sol | medium | 1 | 0 | 0.00 | over 15,423 | not measurable yet | | | |
| T0 | gpt-6.3-astra | medium | 20 | 0 | 0.00 | over 267,735 | not measurable yet | | | |
| T1 | gpt-6.2-sol | medium | 31 | 1 | 0.03 | 1,606,937 | 440,770 to unbounded | 163,031 | 1,432,158 | 11,748 |
| T2 | gpt-6.2-astra | medium | 16 | 2 | 0.12 | 556,726 | 278,363 to unbounded | 28,786 | 525,168 | 2,772 |
| T2 | gpt-6.2-sol | medium | 31 | 2 | 0.06 | 1,132,780 | 487,663 to unbounded | 73,248 | 1,051,992 | 7,540 |
| T2 | gpt-6.3-astra | medium | 20 | 2 | 0.10 | 418,442 | 209,221 to unbounded | 48,614 | 366,700 | 3,126 |

## Run details (mean, with standard deviation)

| Task | Model | Effort | Tokens per run | Requests | Tool calls | Cache hits | Task passed |
|---|---|---|---:|---:|---:|---:|---:|
| T0 | gpt-6.2-astra | medium | 15,414 (22) | 1.0 (0.0) | 0.0 (0.0) | 89% | 14/14 |
| T0 | gpt-6.2-sol | medium | 15,423 (-) | 1.0 (-) | 0.0 (-) | 75% | 1/1 |
| T0 | gpt-6.3-astra | medium | 13,387 (16) | 1.0 (0.0) | 0.0 (0.0) | 76% | 20/20 |
| T1 | gpt-6.2-sol | medium | 51,837 (208) | 3.0 (0.0) | 2.0 (0.0) | 90% | 31/31 |
| T2 | gpt-6.2-astra | medium | 69,591 (11,716) | 4.3 (0.7) | 3.3 (0.7) | 95% | 16/16 |
| T2 | gpt-6.2-sol | medium | 73,083 (9,432) | 4.5 (0.6) | 3.5 (0.6) | 93% | 31/31 |
| T2 | gpt-6.3-astra | medium | 41,844 (282) | 3.0 (0.0) | 2.0 (0.0) | 88% | 20/20 |

## Estimated cost by token type (5-hour points per million tokens)

Rough only: whole-percent readings can shift these weights a lot. Compare tokens per 1% first.

- gpt-6.2-astra medium: uncached input 228.01, cached input 3.77, output 162.11. Cached input costs about 2% of uncached.
- gpt-6.2-sol medium: the fit gave a negative weight, so it is not reliable.
- gpt-6.3-astra medium: the fit gave a negative weight, so it is not reliable.

## Summary

- T0 on gpt-6.2-astra (medium): about 30,828 tokens per 1% of the 5-hour meter, from only 7 points, so treat it as rough.
- T0 on gpt-6.3-astra (medium): about 66,934 tokens per 1% of the 5-hour meter, from only 4 points, so treat it as rough.
- T1 on gpt-6.2-sol (medium): about 178,549 tokens per 1% of the 5-hour meter, from only 9 points, so treat it as rough.
- T2 on gpt-6.2-astra (medium): about 61,858 tokens per 1% of the 5-hour meter.
- T2 on gpt-6.2-sol (medium): about 283,195 tokens per 1% of the 5-hour meter, from only 8 points, so treat it as rough.
- T2 on gpt-6.3-astra (medium): about 104,610 tokens per 1% of the 5-hour meter, from only 8 points, so treat it as rough.

The meter reports whole percents, so the plausible range covers rounding only, not other use of the account.
