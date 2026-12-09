#!/usr/bin/env python3
"""PreToolUse guard: keeps tutor/keys/ away from every agent except the ones
that need it to grade (grader, grade-reviewer).

Reads one hook event as JSON on stdin and decides whether to let the tool
call through. Blocks by exiting 2 with a reason on stderr; allows by
exiting 0.
"""
import json
import re
import sys

ALLOWED_AGENTS = {"grader", "grade-reviewer"}

# Matches "keys" as a whole path segment followed by a slash, from any
# depth and with either slash direction, so "keys/0001.json", "./keys/...",
# "cat keys/..." and "../keys/..." all match, while a word that merely ends
# in "keys" (such as "monkeys/" or "donkeys/") does not, because \b requires
# a word-boundary right before the "k".
KEYS_PATH = re.compile(r"\bkeys[/\\]")


def touches_keys(tool_name, tool_input):
    if tool_name in ("Read", "Grep", "Glob"):
        for field in ("file_path", "path", "pattern", "glob"):
            value = tool_input.get(field)
            if isinstance(value, str) and KEYS_PATH.search(value):
                return True
        return False
    if tool_name in ("Bash", "PowerShell"):
        command = tool_input.get("command", "")
        return bool(KEYS_PATH.search(command))
    return False


def main():
    try:
        event = json.load(sys.stdin)
    except (ValueError, json.JSONDecodeError):
        # Malformed input is not this hook's problem to solve; let Claude Code
        # handle it rather than blocking on a guess.
        sys.exit(0)

    tool_name = event.get("tool_name", "")
    tool_input = event.get("tool_input", {}) or {}
    agent_type = event.get("agent_type")

    if not touches_keys(tool_name, tool_input):
        sys.exit(0)

    if agent_type in ALLOWED_AGENTS:
        sys.exit(0)

    who = agent_type or "the main conversation"
    print(
        f"Blocked: {who} tried to read keys/ with {tool_name}. "
        "Answer keys stay with the grader and grade-reviewer subagents; "
        "grade a submission through the grade skill instead of reading the key directly.",
        file=sys.stderr,
    )
    sys.exit(2)


if __name__ == "__main__":
    main()
