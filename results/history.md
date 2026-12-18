# Codex usage history (from local logs)

2910 usage events, 2026-08-30 to 2026-12-17 (UTC). Output includes reasoning.

## 5-hour meter

| Month | Model | Effort | Points | Tokens per 1% | Uncached in | Cached in | Output | Median step |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 2026-08 | gpt-5.6-sol | None | 1 | 151,147 | 28,633 | 119,808 | 2,706 | 151,147 |
| 2026-09 | gpt-5.6-sol | medium | 5 | 172,052 | 23,046 | 146,816 | 2,190 | 197,482 |
| 2026-09 | gpt-6-astra | medium | 7 | 52,083 | 3,914 | 47,159 | 1,010 | 43,998 |
| 2026-09 | mixed |  | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-10 | gpt-6-astra | medium | 52 | 58,374 | 1,769 | 55,739 | 866 | 69,402 |
| 2026-10 | gpt-6.1-sol | medium | 12 | 309,773 | 11,593 | 293,589 | 4,590 | 266,937 |
| 2026-11 | codex-auto-review | low | 179 | 35,035 | 10,245 | 24,743 | 46 | 31,920 |
| 2026-11 | gpt-6-astra | high | 15 | 42,165 | 3,618 | 38,263 | 284 | 69,418 |
| 2026-11 | gpt-6-astra | low | 5 | 136,531 | 17,623 | 118,733 | 176 | 87,910 |
| 2026-11 | gpt-6-astra | medium | 1430 | 102,071 | 1,309 | 100,358 | 403 | 97,851 |
| 2026-11 | gpt-6-luna | medium | 42 | 82,885 | 5,230 | 77,013 | 642 | 67,840 |
| 2026-11 | gpt-6.1-sol | medium | 27 | 154,647 | 8,301 | 145,446 | 900 | 165,700 |
| 2026-11 | gpt-6.2-sol | high | 20 | 424,295 | 6,295 | 415,546 | 2,454 | 433,252 |
| 2026-11 | mixed |  | 333 | 177,962 | 4,964 | 172,119 | 879 | 192,243 |
| 2026-12 | codex-auto-review | low | 28 | 20,264 | 8,194 | 12,027 | 42 | 25,897 |
| 2026-12 | gpt-6-astra | medium | 245 | 81,601 | 2,574 | 78,719 | 307 | 78,066 |
| 2026-12 | gpt-6.1-sol | high | 30 | 363,520 | 8,877 | 352,230 | 2,413 | 366,000 |
| 2026-12 | gpt-6.2-sol | high | 4 | 215,428 | 9,323 | 201,792 | 4,312 | 225,324 |
| 2026-12 | gpt-6.3-astra | low | 7 | 228,186 | 3,857 | 222,885 | 1,445 | 196,377 |
| 2026-12 | gpt-6.3-astra | medium | 42 | 141,930 | 2,707 | 138,517 | 706 | 240,104 |
| 2026-12 | mixed |  | 41 | 124,057 | 7,455 | 116,296 | 306 | 224,783 |

Jumps of 2+ points with under a quarter of the typical logged tokens (likely use outside these logs): 35

- 2026-09-16T21:07: 6% to 8%, 45,890 tokens logged (gpt-6-astra)
- 2026-10-22T05:12: 48% to 54%, 21,779 tokens logged (gpt-6-astra)
- 2026-11-14T22:20: 79% to 86%, 28,198 tokens logged (gpt-6-astra)
- 2026-11-14T22:20: 86% to 88%, 29,002 tokens logged (gpt-6-astra)
- 2026-11-15T02:57: 28% to 32%, 95,202 tokens logged (gpt-6-astra)
- 2026-11-15T08:24: 22% to 24%, 32,415 tokens logged (gpt-6-astra)
- 2026-11-15T20:58: 24% to 28%, 31,728 tokens logged (gpt-6-astra)
- 2026-11-16T02:17: 93% to 100%, 33,728 tokens logged (gpt-6-astra)
- 2026-11-16T17:11: 38% to 40%, 45,878 tokens logged (gpt-6-astra)
- 2026-11-16T21:33: 91% to 97%, 44,439 tokens logged (gpt-6-astra)
- 2026-11-16T21:33: 97% to 100%, 46,184 tokens logged (gpt-6-astra)
- 2026-11-18T16:11: 74% to 80%, 48,065 tokens logged (gpt-6-astra)
- 2026-11-18T16:12: 80% to 83%, 48,668 tokens logged (gpt-6-astra)
- 2026-11-29T04:40: 41% to 49%, 56,419 tokens logged (gpt-6-astra)
- 2026-11-29T04:40: 49% to 53%, 56,789 tokens logged (gpt-6-astra)
- 2026-12-13T01:41: 15% to 19%, 58,784 tokens logged (gpt-6-astra)
- 2026-12-13T07:39: 5% to 14%, 75,271 tokens logged (gpt-6-astra)
- 2026-11-10T05:52: 5% to 9%, 161,051 tokens logged (mixed)
- 2026-11-12T01:14: 28% to 31%, 132,470 tokens logged (mixed)
- 2026-11-12T01:20: 38% to 40%, 0 tokens logged (mixed)
- 2026-11-14T21:58: 29% to 31%, 0 tokens logged (mixed)
- 2026-11-14T22:15: 73% to 76%, 0 tokens logged (mixed)
- 2026-11-15T09:47: 96% to 98%, 64,555 tokens logged (mixed)
- 2026-11-16T02:09: 58% to 63%, 142,975 tokens logged (mixed)
- 2026-11-16T07:59: 50% to 52%, 0 tokens logged (mixed)
- 2026-11-16T17:04: 25% to 27%, 0 tokens logged (mixed)
- 2026-12-12T03:15: 1% to 16%, 194,912 tokens logged (mixed)
- 2026-11-07T03:35: 26% to 33%, 89,093 tokens logged (gpt-6.1-sol)
- 2026-11-10T05:50: 1% to 3%, 77,910 tokens logged (gpt-6.1-sol)
- 2026-11-06T04:19: 36% to 42%, 20,193 tokens logged (gpt-6-astra)
- 2026-11-12T01:03: 6% to 9%, 16,691 tokens logged (codex-auto-review)
- 2026-11-13T00:19: 9% to 14%, 25,969 tokens logged (codex-auto-review)
- 2026-11-16T02:01: 11% to 13%, 18,894 tokens logged (gpt-6-luna)
- 2026-12-11T22:55: 23% to 25%, 15,039 tokens logged (gpt-6.3-astra)
- 2026-12-12T07:25: 20% to 37%, 67,764 tokens logged (gpt-6.3-astra)

## Weekly meter

| Month | Model | Effort | Points | Tokens per 1% | Uncached in | Cached in | Output | Median step |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 2026-09 | gpt-6-astra | medium | 1 | 283,147 | 13,203 | 263,424 | 6,520 | 283,147 |
| 2026-09 | mixed |  | 1 | 751,499 | 96,257 | 647,552 | 7,690 | 751,499 |
| 2026-10 | gpt-6-astra | medium | 8 | 366,533 | 10,612 | 350,528 | 5,393 | 401,220 |
| 2026-10 | gpt-6.1-sol | medium | 1 | 1,486,255 | 85,973 | 1,366,400 | 33,882 | 1,486,255 |
| 2026-11 | gpt-6-astra | high | 2 | 223,382 | 19,310 | 202,624 | 1,448 | 223,382 |
| 2026-11 | gpt-6-astra | medium | 210 | 584,627 | 14,639 | 567,670 | 2,317 | 583,644 |
| 2026-11 | gpt-6-luna | medium | 1 | 381,126 | 28,234 | 347,136 | 5,756 | 381,126 |
| 2026-11 | gpt-6.1-sol | medium | 48 | 78,708 | 5,672 | 72,547 | 490 | 419,500 |
| 2026-11 | gpt-6.2-sol | high | 4 | 2,127,019 | 31,572 | 2,083,136 | 12,312 | 2,399,710 |
| 2026-11 | mixed |  | 114 | 1,030,424 | 43,763 | 982,378 | 4,283 | 810,300 |
| 2026-12 | gpt-6-astra | medium | 86 | 225,683 | 4,521 | 220,309 | 853 | 442,767 |
| 2026-12 | gpt-6.1-sol | high | 4 | 2,423,481 | 58,627 | 2,348,832 | 16,022 | 2,543,113 |
| 2026-12 | gpt-6.2-sol | high | 1 | 185,867 | 20,692 | 155,648 | 9,527 | 185,867 |
| 2026-12 | gpt-6.3-astra | low | 1 | 1,439,659 | 42,329 | 1,387,136 | 10,194 | 1,439,659 |
| 2026-12 | gpt-6.3-astra | medium | 5 | 746,258 | 20,624 | 721,126 | 4,507 | 1,115,042 |
| 2026-12 | mixed |  | 15 | 696,625 | 91,438 | 603,170 | 2,017 | 420,812 |

Jumps of 2+ points with under a quarter of the typical logged tokens (likely use outside these logs): 6

- 2026-11-12T00:22: 12% to 15%, 111,906 tokens logged (gpt-6-astra)
- 2026-11-26T07:43: 6% to 10%, 240,730 tokens logged (gpt-6-astra)
- 2026-12-01T18:31: 36% to 52%, 337,501 tokens logged (gpt-6-astra)
- 2026-12-17T03:22: 44% to 74%, 286,732 tokens logged (gpt-6-astra)
- 2026-11-07T02:25: 16% to 18%, 39,990 tokens logged (gpt-6.1-sol)
- 2026-11-10T02:20: 21% to 64%, 292,455 tokens logged (gpt-6.1-sol)
