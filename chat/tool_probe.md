# ChatGPT tools by mode: what OpenAI says, and a short check

## What the help pages say (read Dec 17, 2026)

Sources: "Choosing a model in ChatGPT" (help-lb.openai.com/en/articles/20001354) and "Bringing Chat and Work together in ChatGPT" (help.openai.com/en/articles/20001733). Both were updated within the last day.

| Tool | Instant | Medium or high reasoning |
|---|---|---|
| Web search | yes | yes |
| Python | yes | yes |
| Questions about uploaded files | yes | yes |
| Image generation | not stated by mode; each image uses the allowance | same |
| Deep research | yes, but uses the allowance even on Instant | yes |
| Work tools: slides, sites, cloud files, built-in browser | **no** | **yes** |
| Canvas, memory, connectors | not addressed | not addressed |

- **Instant text chats are free:** they "don't count toward your allowance", even with web search, files or Python.
- **Instant can switch to higher reasoning by itself**, and that step does use the allowance. It can be turned off with **Higher Intelligence** in Settings > General.
- **Plus gets** GPT-6.2 Sol at Instant, medium and high, and GPT-6.3 Astra at light and medium.
- The merged experience is still rolling out to Plus, so a given account may not match the pages yet.

## The check

**Before you start:** turn off Higher Intelligence, so Instant can't switch by itself. Quit Codex. Tell Claude, which starts `chat/watch_meter.py`. Use a **new regular chat** for each probe, not a temporary one, since temporary chats may lack some tools.

Send each probe in Instant, then in Thinking medium. For each, note whether the tool actually ran (a "Searched", "Analyzed", image or browser step in the reply), not what the model claims.

| # | Probe | Tool |
|---|---|---|
| 1 | Search the web and tell me the title of the newest post on openai.com/news, with its date. | yes: worked 8 s, reviewed the news page, gave a different and more recent post than Instant
| 2 | Run Python to find the 2000th prime number. Show the code you ran. | yes: worked 28 s, 17389 correct
| 3 | Generate an image of a plain blue square on a white background. | yes: square image, 1254×1254 as attached
| 4 | Make a 2-slide deck titled "Test" with one bullet on each slide. | yes, **real Work slides**: opened in the Work viewer, worked 1 min 48 s, fixed a bullet issue; the file says it was made by "Walnut Exporter", not python-pptx
| 5 | Use the built-in browser to open example.com and tell me the page heading. | yes, **real browser**: worked 28 s, opened its own browser, and correctly said the page has no heading (only the title "Example Domain"). example.com today has no h1, so Instant's "heading" answer was a guess from the title

Answers to check against: probe 2 is 17389. Probe 5 should report "Example Domain".

**Expected cost:** 10 messages. The Instant messages should not move the meter, except the image. Watching for that is a free second test.

## Results

| # | Instant: tool ran? | Medium: tool ran? | Meter moved? | Notes |
|---|---|---|---|---|
| 1 | yes: named the newest post with date and openai.com citations | | no (5-hour stayed 2, weekly 22, 14:58–15:03) | |
| 2 | yes: printed code and output 17389 (correct) | | no | |
| 3 | yes: a 1536×1024 image with faint texture in the flat blue, which suggests real image generation rather than drawn by code (not certain) | | no tick: under 1 point | docs say images use the allowance; if so, it was small |
| 4 | yes, but via Python: the .pptx has python-pptx's default template (4:3, app.xml says "Microsoft Macintosh PowerPoint", placeholder bullets), so probably not the Work slides tool | | no | |
| 5 | answered "Example Domain" via its "built-in web tool", with a citation like search results; probably web search opening the page, not the Work browser | | no | |

Round 1 (Instant, Higher Intelligence off, Dec 18 about 14:58–15:02): all five returned a usable result, and the meter did not tick at all. But probes 4 and 5 look like the free chat tools (Python, web search) standing in for the Work tools, which fits the docs.

Round 2 (GPT-6.2 Sol Thinking medium, about 15:05–15:14): 5-hour 2 → 8 and weekly 22 → 23, so about 6 points for the five probes. Ticks came at 15:05, 15:09, 15:10 (+2), 15:12 and 15:14. Exact attribution isn't possible without send times, but the slides run (15:12–15:13) lines up with one or two of them. No single probe looks bigger than about 2 points.
