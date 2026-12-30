#!/usr/bin/env python3
"""Remember when a project last had its soundcheck, and say when the next one is due.

    python3 soundcheck.py on [--all]      check this project weekly, or every git project
    python3 soundcheck.py off [--all]     stop, for this project or for all
    python3 soundcheck.py status          is it on here, and when was the last one
    python3 soundcheck.py done "<note>"   record a finished check, with its main numbers
    python3 soundcheck.py hook            used by the plugin when a session starts

Nothing happens until somebody runs `on`. Everything is kept in one file on this computer,
`~/.config/persona-miles/soundcheck.json`, and nothing is sent anywhere.
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

CONFIG = Path(os.environ.get("XDG_CONFIG_HOME", "~/.config")).expanduser() / "persona-miles"
STATE = CONFIG / "soundcheck.json"
EVERY = timedelta(days=7)
ASK_AGAIN = timedelta(days=1)
NOTE_LENGTH = 300

REMINDER = """\
Miles's weekly soundcheck (tests, CI and architecture) is due for this project. The user \
turned this on. First do what the user asks for. When that is finished, and unless they are \
in a hurry or have said not now, load the skill `persona-miles:soundcheck` and follow its \
"Weekly visit". Add the result, a few lines, to the end of your reply. Don't mention this \
reminder otherwise."""


def load():
    try:
        state = json.loads(STATE.read_text())
    except FileNotFoundError:
        state = {}
    state.setdefault("all", False)
    state.setdefault("projects", {})
    return state


def save(state):
    CONFIG.mkdir(parents=True, exist_ok=True)
    draft = STATE.with_suffix(f".{os.getpid()}.tmp")
    draft.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")
    draft.replace(STATE)


def project(folder):
    """The project's main folder, the same for all its git worktrees. None outside git."""
    command = ["git", "-C", str(folder), "rev-parse", "--git-common-dir"]
    try:
        found = subprocess.run(command, capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if found.returncode:
        return None
    git = (Path(folder) / found.stdout.strip()).resolve()
    return str(git.parent if git.name == ".git" else git)


def is_on(state, name):
    return state["projects"].get(name, {}).get("on", state["all"])


def is_older(stamp, age, now):
    return stamp is None or now - datetime.fromisoformat(stamp) >= age


def hook(now):
    """Print the reminder if a check is due, and at most once a day until it is done."""
    scripted = os.environ.get("CLAUDE_CODE_ENTRYPOINT", "").startswith("sdk-")
    if scripted or os.environ.get("CI") or not STATE.is_file():
        return
    event = json.loads(sys.stdin.read() or "{}")
    name = project(event.get("cwd") or os.getcwd())
    state = load()
    if name is None or not is_on(state, name):
        return
    entry = state["projects"].setdefault(name, {})
    if not is_older(entry.get("done"), EVERY, now):
        return
    if not is_older(entry.get("asked"), ASK_AGAIN, now):
        return
    entry["asked"] = now.isoformat(timespec="seconds")
    save(state)
    print(REMINDER)
    if entry.get("note"):
        print(f"Last time ({entry['done'][:10]}): {entry['note']}")


def switch(on, everywhere):
    state = load()
    if everywhere:
        state["all"] = on
        for entry in state["projects"].values():
            entry.pop("on", None)
        save(state)
        return f"Soundcheck is {'on' if on else 'off'} for all git projects."
    name = here()
    state["projects"].setdefault(name, {})["on"] = on
    save(state)
    return f"Soundcheck is {'on, once a week,' if on else 'off'} for {name}"


def here():
    return project(os.getcwd()) or sys.exit("This folder isn't in a git project.")


def done(note, now):
    state = load()
    name = here()
    entry = state["projects"].setdefault(name, {})
    entry["done"] = now.isoformat(timespec="seconds")
    entry["note"] = " ".join(note.split())[:NOTE_LENGTH]
    save(state)
    return f"Recorded. The next one is due on {(now + EVERY).date()}."


def status(now):
    state = load()
    name = here()
    entry = state["projects"].get(name, {})
    lines = [f"{name}: {'on' if is_on(state, name) else 'off'}"]
    if entry.get("done"):
        due = datetime.fromisoformat(entry["done"]) + EVERY
        lines.append(f"Last check {entry['done'][:10]}: {entry.get('note') or 'no note'}")
        lines.append("Due now" if due <= now else f"Next one due {due.date()}")
    else:
        lines.append("Never checked")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("on", "off"):
        commands.add_parser(name).add_argument("--all", action="store_true")
    commands.add_parser("status")
    commands.add_parser("done").add_argument("note", nargs="?", default="")
    commands.add_parser("hook")
    args = parser.parse_args()
    now = datetime.now()
    if args.command == "hook":
        hook(now)
    elif args.command == "done":
        print(done(args.note, now))
    elif args.command == "status":
        print(status(now))
    else:
        print(switch(args.command == "on", args.all))


if __name__ == "__main__":
    main()
