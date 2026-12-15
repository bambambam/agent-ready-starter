# Agent-Ready Starter (plugin)

Two small guardrails for Claude Code, packaged as a plugin.

- **code-reviewer subagent:** reviews your current diff for real bugs, security issues and broken project rules, with file and line for each finding. Ask: "have the code-reviewer subagent review my changes".
- **block_secrets hook:** a PreToolUse hook that stops writes and shell commands containing things that look like AWS, GitHub, Anthropic, OpenAI, Slack, Stripe or Google keys, private keys, or hard-coded passwords. Placeholders like `your_api_key` are allowed.

The hook needs `python3` (3.9+) and no packages. It matches patterns, so treat it as a seatbelt, not a security boundary.

The plugin can't carry permission rules. To also stop Claude from reading `.env` files, copy the `permissions` block from this repository's `.claude/settings.json` into your project.

MIT licensed. Not affiliated with or endorsed by Anthropic.
