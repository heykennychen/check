# Long-chat test (ChatGPT)

**Question:** do long conversations explain the large per-message costs others report (9–24% of the 5-hour meter for one answer), when our short fresh-chat messages cost about 0.3% or less?

This uses a synthetic document (`chat/doc.txt`, made by `chat/make_doc.py`: 3,000 lines like "Entry f_0001 adds 7312.", about 72K characters). It contains no personal data.

## Before starting

- Nothing else may use the allowance: Codex closed, no voice, no images, no other devices.
- **Higher Intelligence** off (Settings > General), so Instant cannot switch itself up.
- Use a new chat for each part, and not inside a project.
- Paste the document as text, not as a file attachment, so this tests a long conversation and not file tools.
- Run `python3 chat/watch_meter.py` to log the meter every 15 s. **Wait about 1 minute after each answer** before sending the next message, and tell me when each one is sent.

## Part A: Instant, long document (does Instant count?)

1. New chat, Instant. Paste the whole document, then on a new line: `Using only the document above, what number does entry f_0137 add? Reply with the number only.`
2. Same chat: `What number does entry f_1450 add? Number only.`
3. Same chat: `What number does entry f_2999 add? Number only.`

## Part B: Thinking medium, long document (cost of a long chat)

1. New chat, GPT-6.2 Sol Thinking medium (the model most of the complaints name). Paste the document, then: `Using only the document above, what number does entry f_0802 add? Reply with the number only.`
2. Same chat: `What number does entry f_2210 add? Number only.`
3. Same chat: `What number does entry f_1777 add? Number only.`
4. Same chat: `What number does entry f_0499 add? Number only.`
5. Optional, at least 30 minutes later, same chat: `What number does entry f_2604 add? Number only.` (tests whether returning to an idle long chat costs more)

## Part C: GPT-6.2 Sol Thinking high, one hard question, no document

New chat, GPT-6.2 Sol Thinking high: `How many ways are there to tile a 3 by 12 rectangle with 1 by 2 dominoes? Derive a recurrence, prove it, and give the number.` (answer: 2131)

This tests the chat claims that one High answer costs 9–24% (one names 6.2 at High). Our earlier high message was a short counting question with no visible thinking, so it didn't test this.

## Answer key (for checking; don't paste it)

f_0137 9145, f_1450 6414, f_2999 9574, f_0802 6111, f_2210 2181, f_1777 2065, f_0499 3148, f_2604 3063. 3×12 domino tilings: 2131.

## Results

| Part | Message | Mode | Answer right? | Thinking shown? | 5-hour before → after | Weekly before → after |
|---|---|---|---|---|---|---|
| A | 1–3 | Instant | 3/3 | not reported | 0 → 0 (window never started) | 21 → 21 |
| B | 1–4 | 6.2 Sol medium | 4/4 | short: 'worked for' a few seconds (6 s and 4 s on 2 and 3); used a file-reading plugin | 0 → 1 (window started 14:51) | 21 → 22 |
| B | 5 | medium | | | | |
| C | 1 | 6.2 Sol high | yes (2131, correct recurrence a_n = 4a_{n-2} - a_{n-4}) | no time stated; seemed a bit longer; drew figures inline (not image generation, per the user) | 1 → 2 (tick at 14:55:32) | 22 → 22 |

Notes:
- The paste was turned into a file attachment ("Pasted text.txt") in Part A, so Part A tests Instant with an attached text file, not literal pasted text. The other parts get the same treatment, so they stay comparable.
- Part A: the 5-hour reset time kept moving with the clock (an unused window), so these messages charged nothing, not just under 1 point.
- Part B: all four messages together moved the 5-hour meter from 0 to 1, so under 2 points, or about 0.5% or less each. The weekly tick from 21 to 22 is most likely rounding (it was probably close to 22 already). Because the document was a file read through a plugin, each question may have pulled in only part of it, so this is not a pure long-conversation test.
- Part C: one long, structured High answer moved the 5-hour meter by one tick, so under 2 points, and the weekly not at all. The tick could also include a late charge from Part B. Either way, this is far below the 9–24% others report for one High answer.
- Total for Parts A to C (8 messages): 5-hour 0 → 2, weekly 21 → 22.
