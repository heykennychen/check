# Codex tools by reasoning level (Dec 17, 2026)

Checked with `codex debug prompt-input` on Codex CLI 0.177.4 for every listed model at every reasoning level it offers. This shows the request Codex would send, without calling a model.

## Findings

- **The tools do not depend on the reasoning level.** Every model gets the same tools at low through max, and at ultra and persistent where offered.
- **Two levels change the instructions, not the tools:**
  - **ultra** turns on proactive subagents: the model is told to hand work to other agents whenever that could save time or improve quality. At every other level it may only spawn subagents when asked.
  - **persistent** (GPT-6.3 Astra only) adds a long-running mode with a 24-hour budget that renews every 12 hours, and tells the model to do useful follow-up work beyond the request.
- **The model matters more than the level:**

| Model | Tools | Difference from GPT-6.3 Astra |
|---|---:|---|
| GPT-6.3 Astra, 6.2 Astra, 6.2 Sol | 18 | none |
| GPT-6.1 Terra, 6.1 Sol, 6 Astra, 6 Sol, 6 Luna | 17 | no `send_message_to_user_async` |
| GPT-5.6 Luna | 6 | no subagent tools, no `clock`, `sleep` or async messaging |

## Not covered

- **Server-side limits:** OpenAI could still reject or ignore a tool at some level after the request is sent. Testing that needs real calls, which use allowance.
- **Web search** isn't in the previewed request at any level, so it is probably added on OpenAI's side or by a setting. The catalog lists it as supported for every model.
- **ChatGPT** (Work mode and chat) has its own tools, which this check cannot see.
- Settings, plugins or MCP servers in `config.toml` add tools, but not by level.
