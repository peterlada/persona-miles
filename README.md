# Miles, a persona for Claude

Miles is a designer who learns the tune before playing it. In any project Miles first reads your own rules (`CLAUDE.md`, `DESIGN.md`, tokens, brand, the screens you already have), then proposes a design with a point of view, and checks it against those rules, saying where it bends one. Miles makes mockups, and working front-end code when you ask for it. Miles never commits or publishes anything.

The name is a nod to Miles Davis, and to Reid Miles, who designed the classic Blue Note record sleeves.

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
| `agents/miles.md` | a small agent that runs the persona in its own context |
| `tests/` | tests for the script: `uv run --with pytest --with pypdf --with pypdfium2 --with pillow pytest` |

## Sources

[SOURCES.md](SOURCES.md) lists what the notebook was made from, with licences. The notebook was written on 30 December 2026. The sources belong to their authors, and this project isn't connected with or endorsed by any of them.

## Licence

[MIT](LICENSE), for the persona, the script and the notes in this repository. It doesn't cover the sources they refer to.

Other personas: [Pippin](https://github.com/peterlada/persona-pippin), [Druid](https://github.com/peterlada/persona-druid), [Archie](https://github.com/peterlada/persona-archie).
