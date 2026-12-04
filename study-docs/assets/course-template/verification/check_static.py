"""Check a built course and its Markdown sources against the reference course conventions.

Errors fail the run: broken links or anchors, links that leave the site, duplicate ids, formula
errors, missing chapter structure or progress keys, stale pages, source previews that differ
from the source, an overview that repeats the chapter summary, and footer lines packed into one
field. Warnings flag authoring conventions of the reference course; --strict fails on them too.
Uses only the Python standard library.
"""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import unquote, urlsplit

COURSE = Path(__file__).resolve().parents[1]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source",
        "track", "wbr"}
LINK_TAGS = {"a", "link", "script", "img", "source", "video", "audio", "iframe"}
GROUPS = ("导读", "全景", "运行", "原理", "掌握", "证据", "速查")
FULL_WIDTH = re.compile("[，。：；？！、（）“”‘’]")
# Half-width punctuation glued to the following Chinese character, e.g. "注意:这里".
TIGHT = re.compile(r"[,.:;?!](?=[一-鿿])")
BLOCK_OPEN = re.compile(r"<(div|figure|details|section|aside|blockquote|ul|ol|table|svg)\b", re.I)
BLOCK_CLOSE = re.compile(r"</(div|figure|details|section|aside|blockquote|ul|ol|table|svg)>", re.I)


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.children = tag, attrs, parent, []

    def classes(self):
        return self.attrs.get("class", "").split()

    def iter(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.iter()

    def text(self):
        return "".join(child if isinstance(child, str) else child.text() for child in self.children)

    def find(self, predicate):
        return [node for node in self.iter() if predicate(node)]


class Tree(HTMLParser):
    def __init__(self, markup):
        super().__init__(convert_charrefs=True)
        self.root = self.current = Node("#document", {}, None)
        self.feed(markup)
        self.close()

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {key: value or "" for key, value in attrs}, self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.current.children.append(Node(tag, {key: value or "" for key, value in attrs}, self.current))

    def handle_endtag(self, tag):
        node = self.current
        while node.parent is not None and node.tag != tag:
            node = node.parent
        if node.parent is not None:
            self.current = node.parent

    def handle_data(self, data):
        self.current.children.append(data)


def tagged(tag=None, cls=None, attr=None):
    return lambda node: ((tag is None or node.tag == tag) and (cls is None or cls in node.classes())
                         and (attr is None or attr in node.attrs))


def plain(markup):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", markup).replace("**", "")).strip()


def same_sentence(a, b):
    def normal(text):
        return re.sub(r"[\s。.!！?？]+", "", plain(text))
    return normal(a) == normal(b)


def prose(markdown):
    """Yield (line number, text) for reader-facing prose, without code, math, tags or link targets."""
    fence = math = False
    for number, line in enumerate(markdown.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if math:
            math = "\\]" not in line
            continue
        if stripped.startswith("\\[") and "\\]" not in stripped[2:]:
            math = True
            continue
        text = re.sub(r"`[^`]*`", " ", line)
        text = re.sub(r"\\\(.*?\\\)|\\\[.*?\\\]", " ", text)
        text = re.sub(r"<[^>]*>", " ", text)
        text = re.sub(r"\]\([^)]*\)", "]", text)
        text = re.sub(r"\{#[a-z0-9-]+\}\s*$", "", text)
        yield number, text


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def error(self, where, message):
        self.errors.append(f"{where}: {message}")

    def warn(self, where, message):
        self.warnings.append(f"{where}: {message}")


def check_site(site, project, course, report, facts):
    chapters = course["chapters"]
    pages = [site / "index.html", *sorted((site / "pages").glob("*.html")),
             *sorted((site / "sources").rglob("*.html"))]
    trees = {page: Tree(page.read_text(encoding="utf-8")).root for page in pages}
    ids = {}
    for page, tree in trees.items():
        label = page.relative_to(site).as_posix()
        found = [node.attrs["id"] for node in tree.find(tagged(attr="id"))]
        ids[page] = set(found)
        for duplicate in sorted({item for item in found if found.count(item) > 1}):
            report.error(label, f"duplicate id {duplicate!r}")
        if tree.find(tagged(cls="katex-error")):
            report.error(label, "KaTeX could not render a formula")
        if "MATHPLACEHOLDER" in page.read_text(encoding="utf-8"):
            report.error(label, "unrendered math placeholder")
        for node in tree.find(lambda node: node.tag in ("script", "link")):
            target = node.attrs.get("src") or (node.attrs.get("href") if "stylesheet" in node.attrs.get("rel", "") else "")
            if target and (urlsplit(target).scheme or urlsplit(target).netloc):
                report.error(label, f"runtime asset loads from the network: {target}")

    for page, tree in trees.items():
        label = page.relative_to(site).as_posix()
        for node in tree.find(lambda node: node.tag in LINK_TAGS):
            for attribute in ("href", "src"):
                target = node.attrs.get(attribute)
                if not target:
                    continue
                parts = urlsplit(target)
                if parts.scheme or parts.netloc:
                    continue
                destination = (page.parent / unquote(parts.path)).resolve() if parts.path else page
                if not destination.is_relative_to(site.resolve()):
                    report.error(label, f"{target} leaves the site directory")
                elif not destination.exists():
                    report.error(label, f"broken link {target}")
                elif parts.fragment and destination.suffix == ".html":
                    if destination not in ids:
                        ids[destination] = {node.attrs["id"] for node in
                                            Tree(destination.read_text(encoding="utf-8")).root.find(tagged(attr="id"))}
                    if unquote(parts.fragment) not in ids[destination]:
                        report.error(label, f"missing anchor {target}")

    home = trees[site / "index.html"]
    cards = home.find(tagged(cls="chapter-card"))
    if len(cards) != len(chapters) or home.find(tagged(tag="section", cls="chapter")):
        report.error("index.html", f"expected {len(chapters)} chapter cards and no chapter bodies")
    redirect = site / "pages/index.html"
    if not redirect.exists() or "0;url=../index.html" not in redirect.read_text(encoding="utf-8"):
        report.error("pages/index.html", "the directory entry should redirect to ../index.html")

    expected = {chapter["file"].removesuffix(".md") + ".html": chapter for chapter in chapters}
    for page in sorted((site / "pages").glob("*.html")):
        if page.name != "index.html" and page.name not in expected:
            report.error(page.relative_to(site).as_posix(), "stale page: no chapter in course.json produces it")
    for name, chapter in expected.items():
        page = site / "pages" / name
        label = f"pages/{name}"
        if page not in trees:
            report.error(label, "missing chapter page. Rebuild the course")
            continue
        tree = trees[page]
        if len(tree.find(tagged(tag="section", cls="chapter"))) != 1 or len(tree.find(tagged(tag="h1"))) != 1:
            report.error(label, "expected one chapter section and one h1")
        pagination = [node for nav in tree.find(tagged(tag="nav", cls="chapter-pagination"))
                      for node in nav.find(tagged(tag="a"))]
        if len(pagination) != 2:
            report.error(label, "expected previous and next links in the pagination")
        keys = {node.attrs["data-progress"] for node in tree.find(tagged(attr="data-progress"))}
        key = chapter.get("progress_key", chapter["id"])
        if key not in keys:
            report.error(label, f"no end-of-chapter checkpoint with data-progress=\"{key}\"")

    index_file = site / "assets/search-index.js"
    match = re.search(r"window\.STUDY_CHAPTERS = (\[.*?\]);\n", index_file.read_text(encoding="utf-8")) \
        if index_file.exists() else None
    if not match:
        report.error("assets/search-index.js", "missing or unreadable search index")
    else:
        entries = json.loads(match.group(1))
        if [entry["id"] for entry in entries] != [chapter["id"] for chapter in chapters]:
            report.error("assets/search-index.js", "chapters differ from course.json. Rebuild the course")
        for entry in entries:
            page = (site / entry["url"]).resolve()
            for heading in entry["headings"]:
                if page not in ids or heading["id"] not in ids[page]:
                    report.error("assets/search-index.js", f"missing heading {entry['url']}#{heading['id']}")

    source_root = (project / course["source_root"]).resolve() if "source_root" in course else None
    linked = {(page.parent / unquote(urlsplit(node.attrs["href"]).path)).resolve()
              for page in pages if page.parent.name == "pages"
              for node in trees[page].find(tagged(tag="a", attr="href")) if "sources/" in node.attrs["href"]}
    for page in sorted((site / "sources").rglob("*.html")):
        label = page.relative_to(site).as_posix()
        tree = trees[page]
        if page.resolve() not in linked:
            report.warn(label, "no chapter links this preview. It is left over from an older build")
        preview = tree.find(tagged(attr="data-source-path"))
        code = tree.find(lambda node: node.tag == "code" and node.parent is not None
                         and node.parent.parent is not None and "source-code" in node.parent.parent.classes())
        if not preview or not code or source_root is None:
            report.error(label, "not a source preview of this course. Rebuild into a clean site")
            continue
        source_file = source_root / preview[0].attrs["data-source-path"]
        if not source_file.is_file():
            report.error(label, f"stale preview: {source_file} no longer exists")
            continue
        source = source_file.read_text(encoding="utf-8")
        if code[0].text() != source:
            report.error(label, "preview differs from the source file. Rebuild the course")
        lines = [node.attrs["id"] for node in tree.find(tagged(cls="source-line"))]
        if lines != [f"L{n}" for n in range(1, len(source.splitlines()) + 1)]:
            report.error(label, "line anchors do not match the source lines")
        if not tree.find(lambda node: node.tag == "a" and node.parent is not None
                         and "source-backlinks" in node.parent.classes()):
            report.error(label, "no link back to a chapter")

    bash = shutil.which("bash")
    blocks = [node for tree in trees.values() for node in tree.find(
        lambda node: node.tag == "code" and node.attrs.get("class") in ("language-bash", "language-sh"))]
    for node in blocks if bash else []:
        result = subprocess.run([bash, "-n"], input=node.text(), capture_output=True, text=True)
        if result.returncode:
            report.error("shell block", result.stderr.strip().splitlines()[-1] if result.stderr.strip() else "syntax error")
    facts.update(html_pages=len(pages), chapter_pages=len(expected), source_previews=len(list((site / "sources").rglob("*.html"))),
                 shell_blocks_checked=len(blocks) if bash else 0,
                 formulas=sum(len(tree.find(tagged(cls="katex"))) for tree in trees.values()))


def check_sources(project, course, report, facts):
    chapters = course["chapters"]
    for field in ("footer", "edition"):
        if "\n" in course.get(field, ""):
            report.error("course.json", f"{field!r} spans two lines. Put the second footer line in 'edition'")
    if course.get("short_title", course["title"]) == course["title"]:
        report.warn("course.json", "short_title repeats the title. Use the project name shown in breadcrumbs, "
                                   "e.g. 'Unified Teleop'")
    texts = [course.get(field, "") for field in ("description", "intro", "reading_hint", "units_intro")]
    texts += course.get("home_meta", []) + [chapter["summary"] for chapter in chapters]
    marks = sum(len(FULL_WIDTH.findall(text)) for text in texts)
    if marks:
        report.warn("course.json", f"{marks} full-width punctuation marks in course text. Use half-width marks")

    groups = [chapter["group"] for chapter in chapters]
    if groups[0] != "导读":
        report.warn("course.json", "the first chapter should be the 导读 group")
    for group in ("证据", "速查"):
        if group not in groups:
            report.warn("course.json", f"no {group} chapter. The reference course ends with 证据 and 速查")
    order = [GROUPS.index(group) for group in dict.fromkeys(groups) if group in GROUPS]
    if order != sorted(order):
        report.warn("course.json", "groups are out of the reference order: " + " → ".join(GROUPS))
    runs = [group for i, group in enumerate(groups) if i == 0 or groups[i - 1] != group]
    if len(runs) != len(set(runs)):
        report.warn("course.json", "chapters of one group are not adjacent")
    graduation = next((c for c in chapters if c["id"] == course.get("graduation", chapters[-1]["id"])), None)
    if graduation and graduation["group"] in ("证据", "速查"):
        report.warn("course.json", "graduation points at a 证据/速查 chapter. Set it to the chapter with the "
                                   "graduation task")

    checkpoints = {}
    for index, chapter in enumerate(chapters):
        label = f"chapters/{chapter['file']}"
        path = project / "chapters" / chapter["file"]
        if not path.is_file():
            report.error(label, "missing Markdown source")
            continue
        markdown = path.read_text(encoding="utf-8")
        lines = markdown.splitlines()
        title_line = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
        if title_line is None:
            continue
        heading = re.sub(r"\s+\{#[a-z0-9-]+\}$", "", lines[title_line][2:]).strip()
        if heading == chapter["title"]:
            report.warn(label, "the # heading repeats the navigation title. Say what this chapter does")
        if index and not heading.startswith(f"{chapter['number']} · "):
            report.warn(label, f"start the # heading with \"{chapter['number']} · \" as the reference chapters do")
        paragraph = []
        for line in lines[title_line + 1:]:
            if not line.strip():
                if paragraph:
                    break
                continue
            if line.startswith("#"):
                break
            paragraph.append(line)
        if paragraph and same_sentence(" ".join(paragraph), chapter["summary"]):
            report.error(label, "the overview repeats the summary that the hero already shows. Open with context, "
                                "prerequisites or the goal instead")

        number = str(int(chapter["number"])) if chapter["number"].isdigit() else chapter["number"]
        fence = False
        sections, subsections = [], []
        for line in lines:
            if line.strip().startswith("```"):
                fence = not fence
            if fence:
                continue
            if line.startswith("## "):
                sections.append(line[3:].strip())
            elif line.startswith("### "):
                subsections.append(line[4:].strip())
        unnumbered = [text for text in sections if not re.match(rf"{re.escape(number)}\.\d+ ", text)]
        if unnumbered:
            report.warn(label, f"{len(unnumbered)} ## headings lack \"{number}.N\" numbering, e.g. {unnumbered[0]!r}")
        numbered = [text for text in subsections if re.match(rf"{re.escape(number)}\.\d+\.\d+ ", text)]
        if numbered and len(numbered) != len(subsections):
            report.warn(label, f"### headings mix \"{number}.N.M\" numbers and plain titles. Pick one style per chapter")

        for found in re.finditer(r'<div class="checkpoint"><label>\s*<input[^>]*>\s*(.*?)</label>', markdown, re.S):
            text = plain(found.group(1))
            checkpoints.setdefault(text, []).append(chapter["file"])
            if not text.startswith("我"):
                report.warn(label, "write the checkpoint as a first-person task: 我能解释 / 复现 / 验证 ...")

        depth, fence, raw = 0, False, 0
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            if depth == 0 and re.match(r"<(p|table)( |>)", stripped):
                raw += 1
            depth = max(depth + len(BLOCK_OPEN.findall(stripped)) - len(BLOCK_CLOSE.findall(stripped)), 0)
        if raw:
            report.warn(label, f"{raw} paragraphs or tables written as raw HTML. Write them in Markdown")
        if 'class="code-block"' in markdown or re.search(r"^\s*<pre\b", markdown, re.M):
            report.warn(label, "pre-rendered code blocks. Use fenced code with a language name")
        for figure in re.finditer(r"<figure\b.*?</figure>", markdown, re.S):
            caption = re.search(r"<figcaption[^>]*>(.*?)</figcaption>", figure.group(0), re.S)
            if not caption:
                report.warn(label, "a <figure> has no <figcaption>")
            elif not plain(caption.group(1)).startswith("图 "):
                report.warn(label, f"start figure captions with \"图 {number}-N. \"")

        full, tight = [], []
        for line_number, text in prose(markdown):
            if FULL_WIDTH.search(text):
                full.append(line_number)
            if TIGHT.search(text):
                tight.append(line_number)
        if full:
            report.warn(label, f"full-width punctuation on {len(full)} lines (first: line {full[0]}). "
                               "Use half-width marks followed by a space")
        if tight:
            report.warn(label, f"half-width punctuation without a following space on {len(tight)} lines "
                               f"(first: line {tight[0]})")
    for text, files in checkpoints.items():
        if len(files) > 1:
            report.warn("chapters", f"{len(files)} chapters share the checkpoint {text!r}. Name what this chapter "
                                    "lets the reader do")
    facts.update(chapters=len(chapters), groups=list(dict.fromkeys(groups)))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", type=Path, default=COURSE, help="course directory (default: this course)")
    parser.add_argument("--config", type=Path, help="course.json to read (default: PROJECT/course.json)")
    parser.add_argument("--site", type=Path, help="built site (default: PROJECT, as build.py writes in place)")
    parser.add_argument("--report", type=Path, help="also write the results as JSON")
    parser.add_argument("--strict", action="store_true", help="fail on warnings as well")
    args = parser.parse_args()
    project = args.project.resolve()
    site = (args.site or project).resolve()
    course = json.loads((args.config or project / "course.json").read_text(encoding="utf-8"))
    report, facts = Report(), {}
    if not (site / "index.html").is_file():
        report.error(str(site), "no index.html. Run build.py first or pass --site")
    else:
        check_site(site, project, course, report, facts)
    check_sources(project, course, report, facts)
    for line in report.errors:
        print("ERROR ", line)
    for line in report.warnings:
        print("WARN  ", line)
    print(f"{len(report.errors)} errors, {len(report.warnings)} warnings · "
          + ", ".join(f"{key}={value}" for key, value in facts.items()))
    if args.report:
        args.report.write_text(json.dumps({"facts": facts, "errors": report.errors, "warnings": report.warnings},
                                          ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(1 if report.errors or (args.strict and report.warnings) else 0)


if __name__ == "__main__":
    main()
