# Miles, a persona for Claude

**Not ready yet.** There is nothing to install here so far. This repository holds the reading list for a persona that is still to be written, and the part that lets Miles learn from your own books.

Miles will be a designer who learns the tune before playing it. In any project Miles will:

1. read the project's own instructions, brand and existing screens first,
2. propose a design with a point of view, in type, colour, layout and motion,
3. check the result against those instructions, and say where it bends one.

The name is a nod to Miles Davis, and to Reid Miles, who designed the classic Blue Note record sleeves.

The sources are in [SOURCES.md](SOURCES.md).

## Give Miles your own books

Put anything you want Miles to learn from in the `library/` folder:

- books as `.pdf`, `.epub` or `.docx`,
- articles and notes as `.md`, `.txt`, `.html` or `.css`,
- pictures of work you love, or can't stand. Put them in a folder with a short text file that says which is which, and why.

Then ask Claude to follow `skills/learn/SKILL.md`. It turns new files into text, reads them, and writes notes for Miles to design from. Changed files are learned again. Books with a password or copy protection can't be used.

Git ignores the whole folder, so your books, their text and the notes stay on your computer. To keep the library somewhere else, run:

```bash
uv run skills/learn/scripts/library.py use ~/Documents/design-library
```

To see what has been learned, run `uv run skills/learn/scripts/library.py status`. The tests run with `uv run --with pytest --with pypdf --with pypdfium2 --with pillow pytest`.

Other personas: [Pippin](https://github.com/peterlada/persona-pippin), [Druid](https://github.com/peterlada/persona-druid), [Archie](https://github.com/peterlada/persona-archie).

## Licence

[MIT](LICENSE), for what is written in this repository. It doesn't cover the sources it links to.
