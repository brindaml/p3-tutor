#!/usr/bin/env python3
"""The guard: keeps the answer keys in keys/ away from the main conversation.

A PreToolUse hook registered in .claude/settings.json. Claude Code sends the
hook a JSON object on stdin with tool_name and tool_input; inside a subagent
the object also carries agent_type, the subagent's name, and in the main
conversation it does not. The hook exits 2 to block a call (the model sees the
message on stderr) and 0 to let it go ahead.

Who may read keys/:
- grader: grading needs the key, and grading happens in this subagent.
- grade-reviewer: it checks each verdict against the key, so it needs it too.
Every other agent, and the main conversation (the tutor, quiz and grade
skills), is blocked. Each allowed agent is one more place a key could leak
from, so this list holds only the agents whose job needs the key.

What it blocks, for everyone not allowed:
- Read, Edit, MultiEdit and NotebookEdit of a path inside keys/;
- Glob and Grep whose path, pattern or glob names keys/;
- Grep in content mode over a folder that holds keys/ (the workspace root,
  or no path at all), unless its glob or type keeps it off the keys' JSON;
- Bash and PowerShell commands that name keys/ in any form.
Write is not guarded: writing a new key once, as the quiz skill does, shows
nothing of it.

Known gaps, accepted: a shell command that builds the name without writing
"keys" (such as cat k*s/0001.json, or a recursive grep of the root), and a
copy of a key outside keys/, such as a quiz draft in drafts/.

Input it cannot read is blocked, so a malformed call fails closed.
"""

import json
import re
import sys

ALLOWED_AGENTS = {"grader", "grade-reviewer"}

# "keys" as a whole path segment: at the start or after a separator, quote,
# space or similar, and followed by a slash, the end, or a separator.
KEYS_SEGMENT = re.compile(r"""(^|[/\s"'=:(;|&<>`*])keys(/|$|[\s"');|&<>`*])""", re.IGNORECASE)

BLOCK_MESSAGE = (
    "Blocked by the guard: the answer keys in keys/ are not readable from the "
    "main conversation or by this agent. Grading that needs a key belongs to "
    "the grader subagent; start it with the Agent tool. Never ask for, guess "
    "or reconstruct a key's answers."
)


def normalize(text):
    """Forward slashes, no doubled slashes, so every spelling of a path compares alike."""
    text = str(text).replace("\\", "/")
    return re.sub(r"/+", "/", text)


def names_keys(text):
    if not text:
        return False
    return bool(KEYS_SEGMENT.search(normalize(text)))


def path_holds_keys(path):
    """True when a search rooted at path would reach keys/ (the workspace root, '.', or no path)."""
    if path is None or str(path).strip() == "":
        return True
    p = normalize(path).rstrip("/")
    return p in ("", ".", "./") or p.endswith("/.")


def is_blocked(tool_name, tool_input):
    if tool_name in ("Read", "Edit", "MultiEdit", "NotebookEdit"):
        return names_keys(tool_input.get("file_path") or tool_input.get("notebook_path"))

    if tool_name == "Glob":
        return names_keys(tool_input.get("pattern")) or names_keys(tool_input.get("path"))

    if tool_name == "Grep":
        if names_keys(tool_input.get("path")) or names_keys(tool_input.get("glob")):
            return True
        if tool_input.get("output_mode") == "content" and path_holds_keys(tool_input.get("path")):
            glob = tool_input.get("glob") or ""
            kind = tool_input.get("type") or ""
            # A search kept to files that cannot be a key's JSON is safe.
            if glob and "json" not in glob.lower() and "*" not in glob.split(".")[-1]:
                return False
            if kind and kind.lower() != "json":
                return False
            return True
        return False

    if tool_name in ("Bash", "PowerShell"):
        return names_keys(tool_input.get("command"))

    return False


def main():
    try:
        data = json.loads(sys.stdin.read())
        if not isinstance(data, dict):
            raise ValueError("hook input is not a JSON object")
        tool_name = data.get("tool_name") or ""
        tool_input = data.get("tool_input") or {}
        if not isinstance(tool_input, dict):
            raise ValueError("tool_input is not a JSON object")
    except Exception as error:  # unreadable input: fail closed
        print(f"Blocked by the guard: could not read the hook input ({error}).", file=sys.stderr)
        return 2

    if data.get("agent_type") in ALLOWED_AGENTS:
        return 0

    try:
        if is_blocked(tool_name, tool_input):
            print(BLOCK_MESSAGE, file=sys.stderr)
            return 2
    except Exception as error:  # a bug in the checks: fail closed
        print(f"Blocked by the guard: the check failed ({error}).", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
