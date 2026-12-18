# What other people report about the merged usage (checked Dec 18, 2026)

Sources: GitHub issues on openai/codex and the OpenAI forum thread "Please Keep ChatGPT and Codex Usage Limits Separate" (pages 188–191, about 80 posts). No OpenAI staff statement was found in either. Numbers below are as posters reported them; none were checked.

## Posts with real measurements

| Source | Claim | How it compares with ours |
|---|---|---|
| openai/codex#67942 (Pro, careful log-based method like ours) | Until Dec 15 ~18:00 UTC, 6.3 Astra cost about the same per token as 6.2 Astra. Afterwards about 1.9x more tokens per weekly point for 6.3, still short of the documented 3x | We measured 1.7x per token on Dec 17 (after that change), and 2.8x per task because 6.3 also uses fewer tokens. This agrees |
| Forum, viebahn.l (Plus, log analysis) | Codex cost per token about unchanged by the merge | Agrees with our before/after result |
| agihunt relay, Angaisb_ | Codex limits unchanged on their account | Agrees |
| openai/codex#67148 (Plus, Dec 11) | 3.0M tokens, 98.7% cached, used about 79 points of the 5-hour meter in under 5 minutes | About 38K tokens per 1%. At that rate, the cached input in our 39 coding runs on 6.3 Astra would alone have cost about 38 points. They actually used 16 in total. So it doesn't apply to our account now; it may have been a temporary problem before Dec 15 (compare #67942) |

## Chat cost per message (anecdotes)

- One High-reasoning answer: 9%, 11%, 22%, 24% of the 5-hour meter (four posters).
- Two Medium prompts: about 40%. A Sol Medium review: 18%.
- One web-search question: 2%. A screenshot analysis: 4%. A project-sources lookup: 20%.
- Our test: 6 short messages in fresh chats (Instant, medium, high) moved the meter 1 point in total, with no visible thinking.

Likely reason for the gap: the expensive posts involve long conversations, files, project sources, images or long thinking, which our test deliberately left out. Our Codex data shows uncached input costs at least 10x as much as cached input, so a long chat whose context is re-read uncached would be costly. This is a plausible explanation, not a tested one.

## Contested points

- **Do Instant chats count?** The help pages say no. Forum posters disagree, and nobody shows a clean test. Image generation counts even in Instant (relayed from Support, and in the docs).
- **Weekly meter jumping to 0 overnight** (openai/codex#69020, Plus, evening of Dec 17 to morning of Dec 18): the timing matches the merge reset we saw at 4:59 PM EST on Dec 17 (weekly 84% used to 0% used). The poster may be reading "0% remaining" where it is really "0% used". That is a guess and has not been checked.
- **Instant after hitting the cap:** some say it still works, others say it did not let them continue.
