"""The tutor's guard (tutor/.claude/hooks/keys_guard.py): runs the hook script with sample
PreToolUse inputs on stdin and checks its exit code, 2 for a blocked call and 0 for an
allowed one. Nothing here calls Claude."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parents[1] / "tutor" / ".claude" / "hooks" / "keys_guard.py"
SETTINGS = GUARD.parents[1] / "settings.json"

BLOCKED = 2
ALLOWED = 0


def run_guard(stdin: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(GUARD)], input=stdin, capture_output=True, text=True, timeout=10
    )


def hook_input(tool_name: str, tool_input: dict, agent_type: str | None = None) -> str:
    """A PreToolUse input as Claude Code sends it; agent_type only inside a subagent."""
    data = {
        "session_id": "test",
        "hook_event_name": "PreToolUse",
        "tool_name": tool_name,
        "tool_input": tool_input,
    }
    if agent_type is not None:
        data["agent_type"] = agent_type
        data["agent_id"] = "agent-test"
    return json.dumps(data)


class GuardTestCase(unittest.TestCase):
    def assertExit(self, expected: int, tool_name: str, tool_input: dict, agent_type: str | None = None):
        result = run_guard(hook_input(tool_name, tool_input, agent_type))
        self.assertEqual(
            result.returncode,
            expected,
            f"{tool_name} {tool_input} as {agent_type or 'main conversation'}: "
            f"exit {result.returncode}, stderr {result.stderr!r}",
        )
        return result


class TestMainConversationBlocked(GuardTestCase):
    """The main conversation (no agent_type) cannot reach keys/ with any reading tool."""

    def test_read(self):
        result = self.assertExit(BLOCKED, "Read", {"file_path": "keys/0001.json"})
        self.assertIn("keys/", result.stderr, "the block should tell the model what was blocked")

    def test_read_other_spellings(self):
        for path in (
            "./keys/0001.json",
            "/private/tmp/scenario/keys/0001.json",
            "keys\\0001.json",
            ".\\keys\\0001.json",
            "keys//0001.json",
            "KEYS/0001.json",
        ):
            with self.subTest(path=path):
                self.assertExit(BLOCKED, "Read", {"file_path": path})

    def test_grep_path(self):
        self.assertExit(BLOCKED, "Grep", {"pattern": "answer", "path": "keys"})
        self.assertExit(BLOCKED, "Grep", {"pattern": "answer", "path": "keys/0001.json"})

    def test_grep_glob(self):
        self.assertExit(BLOCKED, "Grep", {"pattern": "answer", "glob": "keys/*.json"})

    def test_grep_whole_workspace_content(self):
        # A content search from the root would print the keys' lines.
        self.assertExit(BLOCKED, "Grep", {"pattern": "answer", "output_mode": "content"})
        self.assertExit(BLOCKED, "Grep", {"pattern": "answer", "path": ".", "output_mode": "content"})

    def test_glob(self):
        self.assertExit(BLOCKED, "Glob", {"pattern": "keys/*.json"})
        self.assertExit(BLOCKED, "Glob", {"pattern": "*.json", "path": "keys"})

    def test_bash(self):
        for command in (
            "cat keys/0001.json",
            "head -n 5 ./keys/0001.json",
            "ls keys",
            "grep -r answer keys/",
            'python3 -c "print(open(\'keys/0001.json\').read())"',
        ):
            with self.subTest(command=command):
                self.assertExit(BLOCKED, "Bash", {"command": command})

    def test_powershell(self):
        for command in ("Get-Content keys/0001.json", "Get-Content .\\keys\\0001.json", "type keys\\0001.json"):
            with self.subTest(command=command):
                self.assertExit(BLOCKED, "PowerShell", {"command": command})

    def test_edit(self):
        # Edit shows the file's text around the change, so it is a read too.
        self.assertExit(BLOCKED, "Edit", {"file_path": "keys/0001.json", "old_string": "a", "new_string": "b"})


class TestOtherAgentsBlocked(GuardTestCase):
    def test_subagent_not_allowed(self):
        for agent in ("lesson-reviewer", "quiz-reviewer", "lesson-planner", "visual-designer"):
            with self.subTest(agent=agent):
                self.assertExit(BLOCKED, "Read", {"file_path": "keys/0001.json"}, agent_type=agent)


class TestGraderAllowed(GuardTestCase):
    def test_grader_reads_key(self):
        self.assertExit(ALLOWED, "Read", {"file_path": "keys/0001.json"}, agent_type="grader")

    def test_grader_other_tools(self):
        self.assertExit(ALLOWED, "Grep", {"pattern": "answer", "path": "keys"}, agent_type="grader")
        self.assertExit(ALLOWED, "Glob", {"pattern": "keys/*.json"}, agent_type="grader")
        self.assertExit(ALLOWED, "Bash", {"command": "cat keys/0001.json"}, agent_type="grader")

    def test_grade_reviewer_reads_key(self):
        self.assertExit(ALLOWED, "Read", {"file_path": "keys/0001.json"}, agent_type="grade-reviewer")


class TestMainConversationOtherReadsAllowed(GuardTestCase):
    """The guard must not get in the way of everything else the tutor does."""

    def test_read_other_files(self):
        for path in ("quizzes/0001.json", "MISSION.md", "NOTES.md", "submissions/s1.json", "lessons/0001-x.html"):
            with self.subTest(path=path):
                self.assertExit(ALLOWED, "Read", {"file_path": path})

    def test_names_that_only_contain_keys(self):
        self.assertExit(ALLOWED, "Read", {"file_path": "notes/monkeys/list.md"})
        self.assertExit(ALLOWED, "Bash", {"command": "echo turkeys/ok"})

    def test_bash_other_commands(self):
        for command in ("ls lessons", "ls", "cat MISSION.md"):
            with self.subTest(command=command):
                self.assertExit(ALLOWED, "Bash", {"command": command})

    def test_powershell_other_commands(self):
        self.assertExit(ALLOWED, "PowerShell", {"command": "Get-Content quizzes/0001.json"})

    def test_glob_and_grep_elsewhere(self):
        self.assertExit(ALLOWED, "Glob", {"pattern": "lessons/*.html"})
        self.assertExit(ALLOWED, "Grep", {"pattern": "objective", "path": "lessons", "output_mode": "content"})
        # Listing matching file names from the root shows no key's contents.
        self.assertExit(ALLOWED, "Grep", {"pattern": "objective"})

    def test_write_new_key(self):
        # The quiz skill writes its key once; writing shows nothing of it.
        self.assertExit(ALLOWED, "Write", {"file_path": "keys/0002.json", "content": "{}"})

    def test_other_tools(self):
        self.assertExit(ALLOWED, "WebSearch", {"query": "what is a hash"})


class TestFailsClosed(GuardTestCase):
    def test_unreadable_input(self):
        for stdin in ("", "not json", "[1, 2]", '{"tool_name": "Read", "tool_input": "keys/0001.json"}'):
            with self.subTest(stdin=stdin):
                self.assertEqual(run_guard(stdin).returncode, BLOCKED)


class TestRegistration(unittest.TestCase):
    """The hook entry in tutor/.claude/settings.json covers the tools and blocks on failure."""

    def test_settings_register_the_guard(self):
        settings = json.loads(SETTINGS.read_text())
        entries = settings["hooks"]["PreToolUse"]
        guard = [
            (entry, hook)
            for entry in entries
            for hook in entry["hooks"]
            if "keys_guard.py" in hook.get("command", "")
        ]
        self.assertEqual(len(guard), 1, "exactly one PreToolUse entry runs keys_guard.py")
        entry, hook = guard[0]
        for tool in ("Read", "Grep", "Glob", "Bash", "PowerShell"):
            self.assertIn(tool, entry["matcher"].split("|"))
        self.assertEqual(hook.get("onFailure"), "block")
        self.assertIn("$CLAUDE_PROJECT_DIR/.claude/hooks/keys_guard.py", hook["command"])


if __name__ == "__main__":
    unittest.main()
