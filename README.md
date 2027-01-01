# Miles, a persona for Claude

Miles is a designer who learns the tune before playing it. In any project Miles first reads your own rules (`CLAUDE.md`, `DESIGN.md`, tokens, brand, the screens you already have), then proposes a design with a point of view, and checks it against those rules, saying where it bends one. Miles makes mockups, and working front-end code when you ask for it. Miles never commits or publishes anything.

Miles can also do a weekly soundcheck of a project: tests, CI time and architecture, in a few lines. It's off until you turn it on.

The name is a nod to Miles Davis, and to Reid Miles, who designed the classic Blue Note record sleeves.

[![Support on Patreon](.github/patreon.svg)](https://www.patreon.com/peterlada)

## Install

In Claude Code, from a terminal:

```bash
claude plugin marketplace add peterlada/persona-miles
claude plugin install persona-miles@persona-miles
```

Start a new session afterwards. There are no version numbers: every change on `main` is an update. To get the latest, run `claude plugin marketplace update persona-miles` and then `claude plugin update persona-miles@persona-miles`, or turn on auto-update for the marketplace under `/plugin` in Claude Code.

## Use

Ask in your own words:

- Ask Miles to design a landing page for this project.
- Have Miles write a DESIGN.md from the screens we already have.
- Ask Miles why our settings page looks like everybody else's.

Claude then hands the work to the `persona-miles:miles` agent. To use Miles in the current conversation instead, type `/persona-miles:miles`.

## The weekly soundcheck

A bandleader listens to the room before the show. Say "Miles, turn on the soundcheck for this project", or "for all my projects". From then on, once a week and after your own work is done, Miles adds a few lines about:

- **tests:** gaps that matter, slow tests, duplicates, and too many slow tests where fast ones would do,
- **CI:** how long you wait, what it costs, and time spent on setup instead of testing,
- **architecture:** infrastructure that isn't in code, domain boundaries, schemas and their validation. If [Archie](https://github.com/peterlada/persona-archie) is installed, Miles can ask for a second opinion.

Miles measures from what is already recorded, proposes three changes at most, and changes nothing until you say yes. If all is well, you get one line. For a longer check at any time, ask for one or type `/persona-miles:soundcheck`.

How it works: when a session starts, a small hook looks at `~/.config/persona-miles/soundcheck.json`. If you never turned the soundcheck on, that file doesn't exist and nothing else runs. The hook sends nothing anywhere, and needs Python 3.

## Give Miles your own books

Miles can learn from anything you put in a library folder:

- books as `.pdf`, `.epub` or `.docx`,
- articles and notes as `.md`, `.txt`, `.html` or `.css`,
- pictures of work you love, or can't stand. Put them in a folder with a short text file that says which is which, and why.

Say "Miles, learn the new books", or type `/persona-miles:learn`. The first time, Claude asks which folder to use. New and changed files are turned into text and read, and Miles writes notes to design from. Books with a password or copy protection can't be used.

The books, their text and the notes stay in that folder on your computer. If you work in a clone of this repository, `library/` is the folder, and git ignores it.

Reading PDFs needs [uv](https://docs.astral.sh/uv/), or Python with `pypdf`.

## What's inside

| Path | What it is |
|---|---|
| `skills/miles/SKILL.md` | the persona: character, how Miles learns a project, designs, checks and reports |
| `skills/miles/references/` | the notebook: design rules in our own words, each with its source |
| `skills/learn/` | how Miles learns from your library, and the script that turns books into text |
| `skills/soundcheck/` | the weekly check of tests, CI and architecture, with its own notebook |
| `hooks/hooks.json` | the reminder for the weekly check |
| `agents/miles.md` | a small agent that runs the persona in its own context |
| `tests/` | tests for the scripts: `uv run --with pytest --with pypdf --with pypdfium2 --with pillow pytest` |

## Sources

[SOURCES.md](SOURCES.md) lists what the notebook was made from, with licences. The notebook was written on 30 December 2026. The sources belong to their authors, and this project isn't connected with or endorsed by any of them.

## Licence

[MIT](LICENSE), for the persona, the scripts and the notes in this repository. It doesn't cover the sources they refer to.

Other personas: [Pippin](https://github.com/peterlada/persona-pippin), [Druid](https://github.com/peterlada/persona-druid), [Archie](https://github.com/peterlada/persona-archie), [Gustave](https://github.com/peterlada/persona-gustave), [Charlotte](https://github.com/peterlada/persona-charlotte).
