"""Tests for the library script. The README has the command to run them."""

import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

import pypdf
import pytest

SCRIPT = Path(__file__).parents[1] / "skills/learn/scripts/library.py"


def run(library, *args, ok=True):
    done = subprocess.run(
        [sys.executable, SCRIPT, "--library", library, *args], capture_output=True, text=True
    )
    assert (done.returncode == 0) == ok, done.stdout + done.stderr
    return done.stdout + done.stderr


def line(output, name):
    return next(row for row in output.splitlines() if f" {name} " in row)


def epub(path, extra=()):
    with zipfile.ZipFile(path, "w") as book:
        book.writestr("META-INF/container.xml", '<rootfile full-path="OPS/book.opf"/>')
        book.writestr(
            "OPS/book.opf",
            '<item id="b" href="two.xhtml"/><item id="a" href="one%20a.xhtml"/>'
            '<itemref idref="a"/><itemref idref="b"/>',
        )
        book.writestr("OPS/one a.xhtml", "<style>x{}</style><h1>Grids</h1><p>Eight &amp; up")
        book.writestr("OPS/two.xhtml", "<h1>Colour</h1><ul><li>One accent</li></ul>")
        for name in extra:
            book.writestr(name, "x")


def pdf(path, password=None):
    writer = pypdf.PdfWriter()
    writer.add_blank_page(200, 200)
    if password:
        writer.encrypt(password)
    writer.write(path)


def test_epub_keeps_reading_order_and_chapter_names(tmp_path):
    epub(tmp_path / "My Book.epub")
    assert "to learn" in line(run(tmp_path, "extract"), "my-book")
    text = (tmp_path / ".text/my-book/part-001.md").read_text()
    assert text.index("[[Grids]]") < text.index("[[Colour]]")
    assert "Eight & up" in text and "- One accent" in text and "x{}" not in text


def test_docx_headings(tmp_path):
    with zipfile.ZipFile(tmp_path / "guide.docx", "w") as book:
        book.writestr(
            "word/document.xml",
            '<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>Tone</w:t></w:r></w:p>'
            '<w:p><w:r><w:t xml:space="preserve">Be </w:t><w:t>kind</w:t></w:r></w:p>',
        )
    run(tmp_path, "extract")
    assert "# Tone\n\nBe kind" in (tmp_path / ".text/guide/part-001.md").read_text()


@pytest.mark.parametrize(
    ("make", "reason"),
    [
        (lambda p: pdf(p.with_suffix(".pdf"), "secret"), "password"),
        (lambda p: p.with_suffix(".pdf").write_bytes(b"not a pdf"), "damaged"),
        (lambda p: p.with_suffix(".epub").write_bytes(b"not a zip"), "zip"),
        (
            lambda p: epub(
                p.with_suffix(".epub"), ["META-INF/encryption.xml", "META-INF/rights.xml"]
            ),
            "copy protection",
        ),
    ],
)
def test_unreadable_books_say_why_and_dont_stop_the_rest(tmp_path, make, reason):
    make(tmp_path / "bad")
    (tmp_path / "good.md").write_text("Fine text")
    output = run(tmp_path, "extract")
    assert "can't read" in line(output, "bad") and reason in line(output, "bad")
    assert "to learn" in line(output, "good")


def test_a_folder_of_text_and_pictures_is_one_source(tmp_path):
    folder = tmp_path / "taste"
    folder.mkdir()
    (folder / "why.md").write_text("I love this")
    (folder / "sleeve.png").write_bytes(b"png")
    assert run(tmp_path, "extract").count("to learn") == 1
    text = (tmp_path / ".text/taste/part-001.md").read_text()
    assert "I love this" in text and str(folder / "sleeve.png") in text


def test_learned_needs_notes_and_a_change_undoes_it(tmp_path):
    book = tmp_path / "type.md"
    book.write_text("Set it tight")
    run(tmp_path, "extract")
    assert "Write notes" in run(tmp_path, "learned", "type", ok=False)
    (tmp_path / "notes").mkdir()
    (tmp_path / "notes/type.md").write_text("")
    assert "Write notes" in run(tmp_path, "learned", "type", ok=False)
    (tmp_path / "notes/type.md").write_text("- Tight type " * 30)
    run(tmp_path, "learned", "type")
    assert line(run(tmp_path, "status"), "type").startswith("learned")
    book.write_text("Set it loose")
    assert line(run(tmp_path, "status"), "type").startswith("changed")
    assert "has changed" in run(tmp_path, "learned", "type", ok=False)
    assert line(run(tmp_path, "extract"), "type").startswith("to learn")


def test_long_text_is_split_without_losing_words(tmp_path):
    words = [f"w{n}" for n in range(12_000)]
    paragraphs = (" ".join(words[n : n + 100]) for n in range(0, len(words), 100))
    (tmp_path / "long.md").write_text("\n\n".join(paragraphs))
    run(tmp_path, "extract")
    parts = sorted((tmp_path / ".text/long").glob("*.md"))
    text = " ".join(part.read_text() for part in parts)
    assert len(parts) == 3
    assert [word for word in text.split() if word.startswith("w")] == words


def test_use_saves_the_choice(tmp_path):
    env = {**os.environ, "XDG_CONFIG_HOME": str(tmp_path / "config")}
    env.pop("MILES_LIBRARY", None)
    for args in (["use", str(tmp_path / "shelf")], ["extract"]):
        done = subprocess.run(
            [sys.executable, SCRIPT, *args], env=env, capture_output=True, text=True, check=True
        )
    assert "shelf" in done.stdout and "It is empty" in done.stdout


def test_pages_without_text_are_marked_and_can_be_drawn(tmp_path):
    pdf(tmp_path / "scan.pdf")
    assert "1 pages without text" in line(run(tmp_path, "extract"), "scan")
    text = (tmp_path / ".text/scan/part-001.md").read_text()
    assert "[[page 1]]" in text and "look at it" in text
    picture = Path(run(tmp_path, "page", "scan", "1").strip())
    assert picture.read_bytes().startswith(b"\x89PNG")
    small = picture.stat().st_size
    run(tmp_path, "page", "scan", "1", "--zoom", "2")
    assert picture.stat().st_size > small
    assert "pages 1 to 1" in run(tmp_path, "page", "scan", "2", ok=False)


def test_extract_one_source(tmp_path):
    (tmp_path / "a.md").write_text("Text")
    (tmp_path / "b.md").write_text("Text")
    output = run(tmp_path, "extract", "a")
    assert line(output, "a").startswith("to learn") and line(output, "b").startswith("new")
    assert "Known: a, b" in run(tmp_path, "extract", "c", ok=False)


def test_a_book_that_failed_is_tried_again(tmp_path):
    (tmp_path / "a.md").write_text("Text")
    run(tmp_path, "extract")
    state = tmp_path / ".text/state.json"
    entry = json.loads(state.read_text())
    entry["a"]["problem"] = "a tool was missing"
    state.write_text(json.dumps(entry))
    assert line(run(tmp_path, "status"), "a").startswith("can't read")
    assert line(run(tmp_path, "extract"), "a").startswith("to learn")


def test_state_is_plain_json(tmp_path):
    (tmp_path / "a.md").write_text("Text")
    run(tmp_path, "extract")
    assert json.loads((tmp_path / ".text/state.json").read_text())["a"]["parts"] == 1
