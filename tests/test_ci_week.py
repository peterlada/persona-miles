"""The week of CI: waits, whole billed minutes, setup share, and runs nobody waited for."""

import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/soundcheck/scripts/ci_week.py"
spec = importlib.util.spec_from_file_location("ci_week", SCRIPT)
ci_week = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ci_week)


def at(clock):
    return f"2026-12-30T{clock}Z"


def run(number, start, end, event="pull_request", branch="topic"):
    return {
        "databaseId": number,
        "workflowName": "CI",
        "headBranch": branch,
        "event": event,
        "createdAt": at(start),
        "updatedAt": at(end),
    }


def job(name, start, end, steps=()):
    return {
        "name": name,
        "startedAt": at(start),
        "completedAt": at(end),
        "steps": [{"name": n, "startedAt": at(a), "completedAt": at(b)} for n, a, b in steps],
    }


def test_each_job_is_rounded_up_to_a_whole_minute():
    jobs = [job("a", "10:00:00", "10:00:10"), job("b", "10:00:00", "10:01:01")]
    lines = ci_week.report([run(1, "10:00:00", "10:01:01")], {1: jobs})
    assert "about 3 billed minutes" in lines[0]


def test_setup_share_counts_setup_steps_only():
    steps = [
        ("Set up job", "10:00:00", "10:00:15"),
        ("Install tools", "10:00:15", "10:00:30"),
        ("Run the tests", "10:00:30", "10:02:00"),
    ]
    jobs = {1: [job("test", "10:00:00", "10:02:00", steps)]}
    text = "\n".join(ci_week.report([run(1, "10:00:00", "10:02:00")], jobs))
    assert "25% setup" in text


def test_only_pull_request_runs_can_be_superseded():
    runs = [
        run(1, "10:00:00", "10:10:00"),
        run(2, "10:04:00", "10:14:00"),
        run(3, "10:05:00", "10:15:00", branch="another"),
        run(4, "10:00:00", "10:10:00", event="push", branch="main"),
        run(5, "10:04:00", "10:14:00", event="push", branch="main"),
    ]
    assert list(ci_week.superseded(runs)) == [1]
    jobs = {r["databaseId"]: [] for r in runs}
    jobs[1] = [job("test", "10:00:00", "10:10:00"), job("late", "10:06:00", "10:08:00")]
    text = "\n".join(ci_week.report(runs, jobs))
    assert "1 pull request runs kept going" in text and "about 8 billed minutes" in text
