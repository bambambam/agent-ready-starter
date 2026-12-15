# agent-ready-starter

A small, free starting point for using Claude Code on a real repository: one CLAUDE.md template, one code-review subagent, and one hook that stops API keys and tokens from being written into your code.

Copy what you want, change it, and keep it. MIT licensed.

> Not affiliated with or endorsed by Anthropic. "Claude" and "Claude Code" are Anthropic's trademarks.

## What's here

| File | What it does |
|---|---|
| `CLAUDE.example.md` | A CLAUDE.md template for TypeScript/Node projects: commands, layout, rules, don't-touch list. Rename to `CLAUDE.md` and fill in the placeholders. |
| `.claude/agents/code-reviewer.md` | A subagent that reviews your diff for real bugs, security issues and broken project rules, with file and line for each finding. Ask: "have the code-reviewer subagent review my changes". |
| `.claude/hooks/block_secrets.py` | A PreToolUse hook that blocks writes and shell commands containing things that look like AWS, GitHub, Anthropic, OpenAI, Slack, Stripe or Google keys, private keys, or hard-coded passwords. Placeholders like `your_api_key` are allowed. |
| `.claude/settings.json` | Wires the hook and denies reading or editing `.env` files. |

## Install as a plugin

In Claude Code (2.1.275 or later):

```
/plugin install agent-ready-starter --marketplace bambambam/agent-ready-starter
```

This adds the code-review subagent and the secret-blocking hook. The `.env` permission rules are not part of the plugin; copy them from `.claude/settings.json` if you want them.

## Install by copying files

```bash
# from your project root
cp -r path/to/agent-ready-starter/.claude .
cp path/to/agent-ready-starter/CLAUDE.example.md CLAUDE.md   # then edit it
```

If you already have `.claude/settings.json`, merge the `hooks` and `permissions` sections instead of overwriting it. Then run `/hooks` and `/agents` in Claude Code to confirm they loaded. The hook needs `python3` (3.9+) and no packages.

## Test the hook

```bash
echo '{"tool_name":"Write","tool_input":{"file_path":"a.ts","content":"const k = \"AKIAZ7Q3VJ5K2M8XW4RT\""}}' \
  | python3 .claude/hooks/block_secrets.py; echo "exit=$?"
```
Exit code 2 with a message means it blocked the write.

## Limits

The hook matches patterns. It reduces accidents; it is not a security boundary and won't catch every secret format. Keep secrets in environment variables or a secret manager, and use a scanner in CI as well.

## Want more?

[Get the full kit](https://buy.polar.sh/polar_cl_tyDqqBOMVQPAXDY26p2dKstUMHyUnleCGuNUU1oGmRK) for $39 USD, a one-time purchase: 8 CLAUDE.md templates, 10 subagents, 8 hooks with tests, 6 skills, 3 MCP server starters and a guide to long autonomous sessions.
