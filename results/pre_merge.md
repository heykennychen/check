# Codex usage benchmark: pre-merge baseline (Dec 17, 2026)

**Account state:** pre-merge. The usage page said the limits were shared across Codex, Work, Workspace Agents and ChatGPT for Excel, and that Chat conversations were not included.

## Main findings

- **GPT-6.3 Astra against GPT-6.2 Astra, coding task:** each run used 0.42% of the 5-hour meter on 6.3 and 1.20% on 6.2, so 6.3 went about 2.9 times as far (roughly 2 to 4 times, allowing for rounding).
- **Why:** 6.3 got about 1.8 times as many tokens per 1%, and it used about 38% fewer tokens to finish the same task.
- **No-tools task:** 6.3 went about 1.7 times as far per run, from only 5 and 6 points, so this is rough.
- **Weekly meter:** it moved 9 points in total, too few to compare models. Across all runs, 1 weekly point went with about 6 five-hour points.
- **Data quality:** 131 of 131 runs were valid and passed, and the meter never moved between runs.

- Runs: 131 valid of 131, 2026-12-17T08:59:18Z to 2026-12-17T10:16:12Z
- Codex version: 0.177.4. Plan: plus. Fixture commit: `649173363bf52bb3b7a63c2de84f6d519b48c36c`
- Global AGENTS.md hash: db126fecd7e7

## 5-hour meter

| Task | Model | Effort | Runs | Points | % per run | Tokens per 1% | Plausible range | Uncached | Cached | Output |
|---|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| T0 | gpt-6.2-astra | medium | 14 | 6 | 0.43 | 35,899 | 29,052 to 46,970 | 3,543 | 31,744 | 612 |
| T0 | gpt-6.2-sol | medium | 1 | 0 | 0.00 | over 15,349 | not measurable yet | | | |
| T0 | gpt-6.3-astra | medium | 20 | 5 | 0.25 | 53,441 | 41,658 to 74,517 | 13,414 | 39,322 | 705 |
| T1 | gpt-6.2-sol | medium | 31 | 9 | 0.29 | 178,217 | 137,729 to 252,422 | 20,526 | 156,373 | 1,318 |
| T2 | gpt-6.2-astra | medium | 15 | 18 | 1.20 | 57,282 | 52,254 to 63,381 | 3,377 | 53,621 | 284 |
| T2 | gpt-6.2-sol | medium | 31 | 8 | 0.26 | 290,407 | 218,233 to 433,909 | 16,642 | 271,735 | 2,030 |
| T2 | gpt-6.3-astra | medium | 19 | 8 | 0.42 | 101,099 | 80,879 to 134,799 | 11,534 | 88,830 | 735 |

## Weekly meter

| Task | Model | Effort | Runs | Points | % per run | Tokens per 1% | Plausible range | Uncached | Cached | Output |
|---|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| T0 | gpt-6.2-astra | medium | 14 | 2 | 0.14 | 107,698 | 63,088 to 367,702 | 10,629 | 95,232 | 1,836 |
| T0 | gpt-6.2-sol | medium | 1 | 0 | 0.00 | over 15,349 | not measurable yet | | | |
| T0 | gpt-6.3-astra | medium | 20 | 0 | 0.00 | over 267,203 | not measurable yet | | | |
| T1 | gpt-6.2-sol | medium | 31 | 1 | 0.03 | 1,603,955 | 439,952 to unbounded | 184,738 | 1,407,354 | 11,863 |
| T2 | gpt-6.2-astra | medium | 15 | 3 | 0.20 | 343,694 | 217,893 to 813,188 | 20,265 | 321,726 | 1,703 |
| T2 | gpt-6.2-sol | medium | 31 | 2 | 0.06 | 1,161,629 | 500,082 to unbounded | 66,568 | 1,086,942 | 8,120 |
| T2 | gpt-6.3-astra | medium | 19 | 1 | 0.05 | 808,792 | 269,597 to unbounded | 92,273 | 710,640 | 5,879 |

## Run details (mean, with standard deviation)

| Task | Model | Effort | Tokens per run | Requests | Tool calls | Cache hits | Task passed |
|---|---|---|---:|---:|---:|---:|---:|
| T0 | gpt-6.2-astra | medium | 15,385 (29) | 1.0 (0.0) | 0.0 (0.0) | 90% | 14/14 |
| T0 | gpt-6.2-sol | medium | 15,349 (-) | 1.0 (-) | 0.0 (-) | 75% | 1/1 |
| T0 | gpt-6.3-astra | medium | 13,360 (19) | 1.0 (0.0) | 0.0 (0.0) | 75% | 20/20 |
| T1 | gpt-6.2-sol | medium | 51,740 (248) | 3.0 (0.0) | 2.0 (0.0) | 88% | 31/31 |
| T2 | gpt-6.2-astra | medium | 68,739 (12,347) | 4.3 (0.7) | 3.3 (0.7) | 94% | 15/15 |
| T2 | gpt-6.2-sol | medium | 74,944 (9,569) | 4.6 (0.6) | 3.6 (0.6) | 94% | 31/31 |
| T2 | gpt-6.3-astra | medium | 42,568 (3,427) | 3.1 (0.2) | 2.1 (0.2) | 89% | 19/19 |

## Estimated cost by token type (5-hour points per million tokens)

Rough only: whole-percent readings can shift these weights a lot. Compare tokens per 1% first.

- gpt-6.2-astra medium: uncached input 173.63, cached input 6.24, output 323.02. Cached input costs about 4% of uncached.
- gpt-6.2-sol medium: the fit gave a negative weight, so it is not reliable.
- gpt-6.3-astra medium: the fit gave a negative weight, so it is not reliable.

## Summary

- T0 on gpt-6.2-astra (medium): about 35,899 tokens per 1% of the 5-hour meter, from only 6 points, so treat it as rough.
- T0 on gpt-6.3-astra (medium): about 53,441 tokens per 1% of the 5-hour meter, from only 5 points, so treat it as rough.
- T1 on gpt-6.2-sol (medium): about 178,217 tokens per 1% of the 5-hour meter, from only 9 points, so treat it as rough.
- T2 on gpt-6.2-astra (medium): about 57,282 tokens per 1% of the 5-hour meter.
- T2 on gpt-6.2-sol (medium): about 290,407 tokens per 1% of the 5-hour meter, from only 8 points, so treat it as rough.
- T2 on gpt-6.3-astra (medium): about 101,099 tokens per 1% of the 5-hour meter, from only 8 points, so treat it as rough.

The meter reports whole percents, so the plausible range covers rounding only, not other use of the account.
