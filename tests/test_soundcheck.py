"""The weekly soundcheck reminder: off by default, once a week, once a day until done."""

import json
import os
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "soundcheck" / "scripts" / "soundcheck.py"


class Desk:
    """A throwaway home folder with one git project in it."""

    def __init__(self, tmp):
        self.config = tmp / "config"
        self.project = tmp / "project"
        self.project.mkdir()
        self.env = {
            k: v for k, v in os.environ.items() if k not in ("CI", "CLAUDE_CODE_ENTRYPOINT")
        }
        self.env["XDG_CONFIG_HOME"] = str(self.config)
        self.state = self.config / "persona-miles" / "soundcheck.json"
        self.git("init", "-q")

    def git(self, *args):
        who = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
        subprocess.run(["git", *who, *args], cwd=self.project, check=True, capture_output=True)

    def run(self, *args, cwd=None, stdin="", **env):
        done = subprocess.run(
            [sys.executable, SCRIPT, *args],
            cwd=cwd or self.project,
            env=self.env | env,
            input=stdin,
            capture_output=True,
            text=True,
        )
        assert done.returncode == 0, done.stderr
        return done.stdout

    def session(self, cwd=None, **env):
        """What the hook adds when a session starts in this folder."""
        folder = cwd or self.project
        return self.run("hook", cwd=folder, stdin=json.dumps({"cwd": str(folder)}), **env)

    def age(self, field, days):
        """Move a stamp back in time."""
        state = json.loads(self.state.read_text())
        for entry in state["projects"].values():
            entry[field] = (datetime.now() - timedelta(days=days)).isoformat()
        self.state.write_text(json.dumps(state))


@pytest.fixture
def desk(tmp_path):
    return Desk(tmp_path)


def test_silent_until_turned_on(desk):
    assert desk.session() == ""
    assert not desk.state.exists()


def test_asks_once_a_day_until_done_then_weekly(desk):
    desk.run("on")
    assert "persona-miles:soundcheck" in desk.session()
    assert desk.session() == ""
    desk.age("asked", 1)
    assert "soundcheck" in desk.session()

    desk.run("done", "1,200 tests,\nCI 9 min")
    desk.age("asked", 6)
    desk.age("done", 6)
    assert desk.session() == ""
    desk.age("done", 7)
    assert "1,200 tests, CI 9 min" in desk.session()


def test_a_check_done_by_hand_counts(desk):
    desk.run("on")
    desk.run("done", "by hand")
    assert desk.session() == ""


def test_worktrees_share_one_schedule(desk, tmp_path):
    desk.git("commit", "-q", "--allow-empty", "-m", "start")
    desk.git("worktree", "add", "-q", str(tmp_path / "other"))
    desk.run("on")
    assert desk.session(cwd=tmp_path / "other") != ""
    assert desk.session() == ""


def test_all_projects_with_one_left_out(desk, tmp_path):
    desk.run("on", "--all")
    desk.run("off")
    assert desk.session() == ""
    desk.run("on")
    assert desk.session() != ""
    assert desk.session(cwd=tmp_path) == "", "outside git"


def test_silent_where_nobody_is_reading(desk):
    desk.run("on")
    assert desk.session(CI="true") == ""
    assert desk.session(CLAUDE_CODE_ENTRYPOINT="sdk-cli") == ""
    assert desk.session(CLAUDE_CODE_ENTRYPOINT="claude-desktop") != ""


def test_status(desk):
    assert "off" in desk.run("status")
    desk.run("on")
    desk.run("done", "CI 9 min")
    said = desk.run("status")
    assert ": on" in said and "CI 9 min" in said and "Next one due" in said
