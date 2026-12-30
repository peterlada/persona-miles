#!/usr/bin/env python3
"""A week of GitHub Actions in one screen: the wait, the billed minutes, and the setup.

    python3 ci_week.py [--days 7] [--runs 150]

Run it inside the project. It only reads, through the `gh` command line tool. Billed minutes
are an estimate: each job is rounded up to a whole minute, on whatever machine it ran.
"""

import argparse
import json
import math
import re
import statistics
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

SETUP = re.compile(
    r"^(set ?up|install|initiali[sz]e|checkout|check out|run actions/|post |complete job"
    r"|stop containers|start |restore|save|cache|download|upload)",
    re.IGNORECASE,
)
FIELDS = "databaseId,workflowName,headBranch,event,status,createdAt,updatedAt"


def gh(*args):
    done = subprocess.run(["gh", *args], capture_output=True, text=True)
    if done.returncode:
        sys.exit(f"gh {args[0]} {args[1]}: {done.stderr.strip()}")
    return json.loads(done.stdout)


def seconds(start, end):
    if not start or not end or start.startswith("0001") or end.startswith("0001"):
        return 0
    gap = datetime.fromisoformat(end.replace("Z", "+00:00")) - datetime.fromisoformat(
        start.replace("Z", "+00:00")
    )
    return max(0, gap.total_seconds())


def superseded(runs):
    """Runs still going when a newer pull request run began on the same branch."""
    lanes = defaultdict(list)
    for run in runs:
        if run["event"].startswith("pull_request"):
            lanes[run["workflowName"], run["headBranch"]].append(run)
    late = {}
    for lane in lanes.values():
        lane.sort(key=lambda run: run["createdAt"])
        for old, new in zip(lane, lane[1:]):
            if old["updatedAt"] > new["createdAt"]:
                late[old["databaseId"]] = new["createdAt"]
    return late


def billed(job, start=None):
    """Whole minutes for a job, from `start` when a newer run had already replaced it."""
    whole = math.ceil(seconds(job["startedAt"], job["completedAt"]) / 60)
    if start is None:
        return whole
    return whole - math.ceil(seconds(job["startedAt"], start) / 60)


def report(runs, jobs_of):
    """The summary lines. `jobs_of` gives the finished jobs of each run, by its id."""
    waits, minutes = defaultdict(list), defaultdict(int)
    count, length, setup = defaultdict(int), defaultdict(float), defaultdict(float)
    late, saved = superseded(runs), 0
    for run in runs:
        name = run["workflowName"]
        waits[name, run["event"]].append(seconds(run["createdAt"], run["updatedAt"]) / 60)
        for job in jobs_of[run["databaseId"]]:
            key = f"{name} / {job['name']}"
            minutes[key] += billed(job)
            count[key] += 1
            length[key] += seconds(job["startedAt"], job["completedAt"])
            for step in job["steps"]:
                if SETUP.match(step["name"]):
                    setup[key] += seconds(step["startedAt"], step["completedAt"])
            if run["databaseId"] in late:
                saved += max(0, billed(job, late[run["databaseId"]]))
    lines = [f"{len(runs)} finished runs, about {sum(minutes.values())} billed minutes", ""]
    lines.append("Wait from push to finish, median (slowest), minutes:")
    for (name, event), all_waits in sorted(waits.items()):
        middle, worst = statistics.median(all_waits), max(all_waits)
        lines.append(f"  {middle:5.1f} ({worst:.1f})  {name}, {event}, {len(all_waits)} runs")
    lines += ["", "Jobs by billed minutes, with average seconds and the share spent on setup:"]
    for key in sorted(minutes, key=minutes.get, reverse=True)[:12]:
        share = setup[key] / length[key] if length[key] else 0
        lines.append(
            f"  {minutes[key]:5d} min  {length[key] / count[key]:5.0f} s  {share:4.0%} setup"
            f"  {key}, {count[key]} times"
        )
    lines += ["", f"{len(late)} pull request runs kept going after a newer push: "]
    lines[-1] += f"about {saved} billed minutes"
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--runs", type=int, default=150, help="read at most this many runs")
    args = parser.parse_args()
    since = (datetime.now(timezone.utc) - timedelta(days=args.days)).strftime("%Y-%m-%d")  # noqa: UP017
    wanted = ["--created", f">={since}", "--limit", str(args.runs), "--json", FIELDS]
    found = gh("run", "list", *wanted)
    runs = [run for run in found if run["status"] == "completed"]
    if not runs:
        sys.exit(f"No finished runs since {since}.")

    def finished_jobs(run):
        jobs = gh("run", "view", str(run["databaseId"]), "--json", "jobs")["jobs"]
        return [job for job in jobs if job["conclusion"] != "skipped"]

    with ThreadPoolExecutor(8) as pool:
        found_jobs = list(pool.map(finished_jobs, runs))
    jobs_of = {run["databaseId"]: jobs for run, jobs in zip(runs, found_jobs)}
    if len(found) == args.runs:
        first = min(run["createdAt"] for run in found)[:10]
        print(f"Only the newest {args.runs} runs, back to {first}. Use --runs for more.")
    print("\n".join(report(runs, jobs_of)))


if __name__ == "__main__":
    main()
