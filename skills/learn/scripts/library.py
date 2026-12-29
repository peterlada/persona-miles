#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pypdf>=5", "pypdfium2>=5", "pillow>=11"]
# ///
"""Turn whatever is in Miles's library folder into text that can be read and learned.

    uv run library.py status            what is new, changed, or waiting to be learned
    uv run library.py extract [<name>]  turn new and changed sources into text
    uv run library.py page <name> 5-8   draw pages of a PDF as pictures, to look at them
    uv run library.py learned <name>    record that the notes on a source are written
    uv run library.py use <folder>      use this folder as the library from now on

A source is a book (.pdf, .epub, .docx), or a folder of loose text and pictures (.md, .txt,
.html, .css, .png, .jpg, .webp, .gif), which counts as one source. The text goes to
`.text/<name>/part-001.md` and so on, inside the library.
Without uv, `python3 library.py` works too; PDFs then need pypdf or pdftotext, and `page`
needs pypdfium2.
"""

import argparse
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

BOOKS = {".pdf", ".epub", ".docx"}
TEXTS = {".md", ".markdown", ".txt", ".html", ".htm", ".css"}
IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
SKIP_DIRS = {".text", "notes", ".git", "node_modules"}
PART_WORDS = 5000
NOTES_WORDS = 50
NO_TEXT = "No text on this page. It is blank or a picture: look at it with `library.py page`."
MAX_ZIP_MEMBER = 50_000_000
CONFIG = Path(os.environ.get("XDG_CONFIG_HOME", "~/.config")).expanduser() / "persona-miles"


class Unreadable(Exception):
    """A source that can't be turned into text, with the reason."""


def library_folder(given):
    """The library: --library, MILES_LIBRARY, the saved choice, or a clone's own library/."""
    if given or os.environ.get("MILES_LIBRARY"):
        return Path(given or os.environ["MILES_LIBRARY"]).expanduser().resolve()
    saved = CONFIG / "library"
    if saved.is_file():
        return Path(saved.read_text().strip())
    root = Path(__file__).resolve().parents[3]
    if (root / ".git").exists():
        return root / "library"
    sys.exit("No library chosen yet. Run: library.py use <folder>")


class Text(HTMLParser):
    """HTML to plain text that keeps headings, list items and paragraphs."""

    BLOCKS = {"p", "div", "br", "tr", "section", "article", "blockquote", "pre", "figcaption"}
    HIDDEN = {"script", "style", "svg", "head", "template"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.hidden = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.HIDDEN:
            self.hidden += 1
        elif re.fullmatch(r"h[1-6]", tag):
            self.out.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "li":
            self.out.append("\n- ")
        elif tag in self.BLOCKS:
            self.out.append("\n\n" if tag == "p" else "\n")

    def handle_startendtag(self, tag, attrs):
        if tag not in self.HIDDEN:
            self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag in self.HIDDEN:
            self.hidden = max(0, self.hidden - 1)
        elif re.fullmatch(r"h[1-6]", tag):
            self.out.append("\n\n")

    def handle_data(self, data):
        if not self.hidden:
            self.out.append(re.sub(r"\s+", " ", data))


def from_html(markup):
    parser = Text()
    parser.feed(markup)
    parser.close()
    return "".join(parser.out)


def tidy(text):
    text = re.sub(r"[ \t\xa0]+", " ", text.replace("\r", "\n"))
    return re.sub(r"\n\s*\n\s*", "\n\n", text).strip()


def member(book, name):
    """One file from a zip, read in memory and never unpacked to disk."""
    if book.getinfo(name).file_size > MAX_ZIP_MEMBER:
        raise Unreadable(f"{name} inside it is too large")
    return book.read(name).decode("utf-8", errors="replace")


def read_epub(path):
    with zipfile.ZipFile(path) as book:
        names = set(book.namelist())
        if "META-INF/encryption.xml" in names and "META-INF/rights.xml" in names:
            raise Unreadable("it has copy protection")
        found = re.search(r'full-path="([^"]+)"', member(book, "META-INF/container.xml"))
        if not found:
            raise Unreadable("the EPUB has no contents list")
        opf_name = html.unescape(found[1])
        opf = member(book, opf_name)
        items = {}
        for tag in re.findall(r"<(?:\w+:)?item\s[^>]*>", opf):
            attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
            items[attrs.get("id")] = unquote(html.unescape(attrs.get("href", "")))
        for ref in re.findall(r'<(?:\w+:)?itemref\s[^>]*idref="([^"]+)"', opf):
            name = str(PurePosixPath(opf_name).parent / items.get(ref, ""))
            if name in names:
                text = tidy(from_html(member(book, name)))
                title = re.search(r"(?m)^#+ (.+)$", text)
                yield (title[1] if title else PurePosixPath(name).stem), text


def read_docx(path):
    with zipfile.ZipFile(path) as book:
        xml = member(book, "word/document.xml")
    lines = []
    for para in re.findall(r"(?s)<w:p[ >].*?</w:p>", xml):
        words = "".join(re.findall(r"(?s)<w:t(?: [^>]*)?>(.*?)</w:t>", para))
        level = re.search(r'<w:pStyle w:val="Heading(\d)"', para)
        lines.append(("#" * int(level[1]) + " " if level else "") + html.unescape(words))
    yield "document", tidy("\n\n".join(lines))


def read_pdf(path):
    try:
        import pypdf
    except ImportError:
        pypdf = None
    if pypdf:
        try:
            reader = pypdf.PdfReader(path)
            if reader.is_encrypted and not reader.decrypt(""):
                raise Unreadable("it needs a password")
            pages = [page.extract_text() or "" for page in reader.pages]
        except pypdf.errors.PyPdfError as error:
            raise Unreadable(f"the PDF is damaged ({error})") from error
    elif shutil.which("pdftotext"):
        run = subprocess.run(
            ["pdftotext", "-enc", "UTF-8", str(path), "-"], capture_output=True, check=False
        )
        if run.returncode:
            raise Unreadable("pdftotext couldn't open it")
        pages = run.stdout.decode("utf-8", errors="replace").removesuffix("\f").split("\f")
    else:
        raise Unreadable("reading PDFs needs uv, pypdf or pdftotext")
    for number, page in enumerate(pages, 1):
        yield f"page {number}", tidy(page) if len(page.split()) > 3 else NO_TEXT


def draw_pages(source, name, pages, zoom, library):
    """Save pages of a PDF as pictures, and return where they are."""
    try:
        import pypdfium2
    except ImportError:
        sys.exit("Drawing pages needs pypdfium2: run this with `uv run`")
    if source["path"].suffix.lower() != ".pdf":
        sys.exit(f"{name} is not a PDF")
    match = re.fullmatch(r"(\d+)(?:-(\d+))?", pages)
    if not match:
        sys.exit("Give one page (12) or a range (12-15)")
    first, last = int(match[1]), int(match[2] or match[1])
    folder = library / ".text" / name / "pages"
    drawn = []
    with pypdfium2.PdfDocument(source["path"]) as book:
        if not 1 <= first <= last <= len(book):
            sys.exit(f"{name} has pages 1 to {len(book)}")
        folder.mkdir(parents=True, exist_ok=True)
        for number in range(first, last + 1):
            page = book[number - 1]
            path = folder / f"page-{number:03}.png"
            page.render(scale=zoom * 1400 / max(page.get_size())).to_pil().save(path)
            drawn.append(path)
    return drawn


def read_folder(files, base):
    for path in files:
        if path.suffix.lower() in IMAGES:
            yield str(path.relative_to(base)), f"A picture. Look at it: {path}"
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix.lower() in {".html", ".htm"}:
            text = from_html(text)
        yield str(path.relative_to(base)), tidy(text)


def text_files(folder):
    return sorted(
        path
        for path in folder.rglob("*")
        if path.is_file()
        and path.suffix.lower() in TEXTS
        and not SKIP_DIRS & set(path.relative_to(folder).parts)
    )


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "source"


def find_sources(library):
    """Every source as {name: {"path", "files"}}, and the files that can't be used."""
    found, unused = {}, []

    def add(path, files):
        name = base = slug(str(path.relative_to(library).with_suffix("")))
        count = 2
        while name in found:
            name, count = f"{base}-{count}", count + 1
        found[name] = {"path": path, "files": files}

    def walk(folder):
        entries = sorted(p for p in folder.iterdir() if not p.name.startswith("."))
        loose = [p for p in entries if p.is_file() and p.suffix.lower() in TEXTS | IMAGES]
        for path in entries:
            if path.is_dir() and path.name not in SKIP_DIRS and not path.is_symlink():
                if (path / ".git").exists():
                    add(path, text_files(path))
                else:
                    walk(path)
            elif path.is_file() and path.suffix.lower() in BOOKS:
                add(path, [path])
            elif path.is_file() and path not in loose:
                unused.append(path)
        if folder == library:
            for path in loose:
                if path.name.lower() != "readme.md":
                    add(path, [path])
        elif loose:
            add(folder, loose)

    walk(library)
    return found, unused


def fingerprint(source):
    digest = hashlib.sha256()
    for path in source["files"]:
        digest.update(path.name.encode() + b"\0" + path.read_bytes())
    return digest.hexdigest()


def write_parts(sections, folder):
    """Join sections into parts of a readable size, each section under its own marker."""
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    parts, words, total, blank = [[]], 0, 0, 0
    for where, text in sections:
        blank += text == NO_TEXT
        paragraphs, first = text.split("\n\n"), True
        while paragraphs:
            piece, size = [], 0
            while paragraphs and (not piece or words + size < PART_WORDS):
                piece.append(paragraphs.pop(0))
                size += len(piece[-1].split())
            if size:
                parts[-1].append(f"[[{where}{'' if first else ', continued'}]]\n\n")
                parts[-1].append("\n\n".join(piece) + "\n\n")
                words, total, first = words + size, total + size, False
            if words >= PART_WORDS or paragraphs:
                parts.append([])
                words = 0
    parts = [part for part in parts if part]
    for number, part in enumerate(parts, 1):
        (folder / f"part-{number:03}.md").write_text("".join(part), encoding="utf-8")
    return {
        "parts": len(parts),
        "words": total - blank * len(NO_TEXT.split()),
        "pages_without_text": blank,
    }


def read_source(source, library):
    path = source["path"]
    suffix = path.suffix.lower() if path.is_file() else ""
    readers = {".pdf": read_pdf, ".epub": read_epub, ".docx": read_docx}
    if suffix in readers:
        return readers[suffix](path)
    return read_folder(source["files"], path if path.is_dir() else library)


def state_of(name, print_now, state, library):
    entry = state.get(name)
    if not entry or entry["fingerprint"] != print_now:
        return "changed" if entry else "new"
    if entry.get("problem"):
        return "can't read"
    if entry.get("learned") and (library / "notes" / f"{name}.md").exists():
        return "learned"
    return "to learn"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--library", help="the library folder, for this run only")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status")
    commands.add_parser("extract").add_argument("name", nargs="?")
    page = commands.add_parser("page")
    page.add_argument("name")
    page.add_argument("pages")
    page.add_argument("--zoom", type=float, choices=[1, 2, 3], default=1)
    commands.add_parser("learned").add_argument("name")
    commands.add_parser("use").add_argument("folder")
    args = parser.parse_args()

    if args.command == "use":
        folder = Path(args.folder).expanduser().resolve()
        folder.mkdir(parents=True, exist_ok=True)
        CONFIG.mkdir(parents=True, exist_ok=True)
        (CONFIG / "library").write_text(f"{folder}\n")
        print(f"Miles's library is now {folder}")
        return

    library = library_folder(args.library)
    if not library.is_dir():
        sys.exit(f"There is no folder {library}")
    state_file = library / ".text" / "state.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    sources, unused = find_sources(library)

    def save():
        state_file.parent.mkdir(exist_ok=True)
        state_file.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")

    if getattr(args, "name", None) and args.name not in sources:
        sys.exit(f"No source is called {args.name}. Known: {', '.join(sources) or 'none'}")

    if args.command == "page":
        print(
            *draw_pages(sources[args.name], args.name, args.pages, args.zoom, library), sep="\n"
        )
        return

    if args.command == "learned":
        if args.name not in state:
            sys.exit(f"{args.name} hasn't been extracted yet")
        if state[args.name]["fingerprint"] != fingerprint(sources[args.name]):
            sys.exit(f"{args.name} has changed since it was extracted: run extract again")
        notes = library / "notes" / f"{args.name}.md"
        if not notes.is_file() or len(notes.read_text().split()) < NOTES_WORDS:
            sys.exit(f"Write notes/{args.name}.md first")
        state[args.name]["learned"] = True
        save()
        print(f"{args.name}: learned")
        return

    prints = {name: fingerprint(source) for name, source in sources.items()}
    if args.command == "extract":
        for name, source in sources.items():
            if args.name and name != args.name:
                continue
            if state_of(name, prints[name], state, library) in {"to learn", "learned"}:
                continue
            entry = {"fingerprint": prints[name]}
            try:
                sections = list(read_source(source, library))
                entry |= write_parts(sections, library / ".text" / name)
                if not entry["words"] and not entry["pages_without_text"]:
                    entry["problem"] = "no text in it"
            except (Unreadable, zipfile.BadZipFile, KeyError, OSError) as error:
                entry["problem"] = str(error) or type(error).__name__
            state[name] = entry
            save()

    print(f"Library: {library}\n")
    for name, source in sources.items():
        entry = state.get(name, {})
        status = state_of(name, prints[name], state, library)
        size = f"{entry['words']} words in {entry['parts']} parts" if "words" in entry else ""
        if entry.get("pages_without_text"):
            size += f", {entry['pages_without_text']} pages without text"
        detail = entry.get("problem") if status == "can't read" else size
        print(f"{status:<11} {name}  ({source['path'].relative_to(library)})  {detail}")
    for name in sorted(set(state) - set(sources)):
        print(f"{'gone':<11} {name}  (its notes, if any, are still used)")
    for path in unused:
        print(f"{'not used':<11} {path.relative_to(library)}  (convert it to PDF or EPUB)")
    if not sources:
        print(
            "It is empty. Drop in books (.pdf, .epub, .docx) or text (.md, .txt, .html)\n"
            "or pictures."
        )


if __name__ == "__main__":
    main()
