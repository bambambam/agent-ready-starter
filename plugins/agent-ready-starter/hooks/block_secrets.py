#!/usr/bin/env python3
"""PreToolUse hook: stop Claude from writing secrets into files or shell commands.

Matcher: Write|Edit|MultiEdit|Bash
Blocks (exit 2, reason on stderr) when the new content looks like a credential.
Stdlib only. Tune PATTERNS for your stack.
"""
import json
import re
import sys

PATTERNS = [
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")),
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{20,}")),
    ("OpenAI-style API key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}")),
    ("Stripe live key", re.compile(r"\b[rs]k_live_[A-Za-z0-9]{20,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("Private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----")),
    ("Generic secret assignment", re.compile(
        r"(?i)\b(?:password|passwd|secret|api[_-]?key|access[_-]?token)\b\s*[:=]\s*['\"][^'\"\s]{12,}['\"]")),
]

# Values that are obviously placeholders are allowed.
PLACEHOLDER = re.compile(r"(?i)(xxx|your[_-]?|example|changeme|placeholder|<[^>]+>|\$\{?[A-Z_]+\}?|dummy|test)")


def texts_from(tool_name, tool_input):
    if tool_name == "Write":
        yield tool_input.get("content", "")
    elif tool_name == "Edit":
        yield tool_input.get("new_string", "")
    elif tool_name == "MultiEdit":
        for edit in tool_input.get("edits", []):
            yield edit.get("new_string", "")
    elif tool_name == "Bash":
        yield tool_input.get("command", "")


def main():
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0  # never break the session on bad input
    tool_name = event.get("tool_name", "")
    tool_input = event.get("tool_input", {}) or {}
    for text in texts_from(tool_name, tool_input):
        for label, pattern in PATTERNS:
            for match in pattern.finditer(text or ""):
                if PLACEHOLDER.search(match.group(0)):
                    continue
                target = tool_input.get("file_path") or "a shell command"
                print(
                    f"Blocked: this looks like a {label} going into {target}. "
                    "Read secrets from an environment variable or a secrets manager instead, "
                    "and never write the literal value.",
                    file=sys.stderr,
                )
                return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
