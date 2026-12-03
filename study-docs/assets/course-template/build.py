"""Build the offline HTML textbook from Markdown; Python dependencies in requirements-build.txt."""
import argparse
import html
import json
import posixpath
from pathlib import Path
import re
import shutil
import subprocess
from string import Template
from urllib.parse import quote, unquote, urlsplit, urlunsplit
from pygments.util import ClassNotFound
from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name, get_lexer_for_filename, TextLexer
from hero_art import THEMES, hero_header
from math_space import coordinate_diagram

TEMPLATE = Path(__file__).resolve().parent
ID_PATTERN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
CHAPTER_FILE = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_-]*\.md")
HEADING_ID = re.compile(r"\s+\{#([a-z0-9]+(?:-[a-z0-9]+)*)\}$")
SOURCE_SUFFIXES = {".py", ".sh", ".yaml", ".yml", ".toml", ".json", ".md"}
escape = html.escape


def load_config(config_file):
    course = json.loads(config_file.read_text(encoding="utf-8"))
    for field in ("id", "title", "description", "intro", "reading_hint"):
        if not isinstance(course.get(field), str) or not course[field].strip():
            raise ValueError(f"Specify a nonempty course {field!r} in {config_file}")
    chapters = course.get("chapters")
    if not isinstance(chapters, list) or not chapters:
        raise ValueError("List at least one chapter in course.json")
    for chapter in chapters:
        for field in ("id", "file", "number", "title", "group", "summary"):
            if not isinstance(chapter.get(field), str) or not chapter[field].strip():
                raise ValueError(f"Specify chapter {field!r}: {chapter}")
        if not ID_PATTERN.fullmatch(chapter["id"]) or not CHAPTER_FILE.fullmatch(chapter["file"]):
            raise ValueError(f"Invalid chapter id or Markdown filename: {chapter}")
        if chapter.get("theme", "start") not in THEMES:
            raise ValueError(f"Unknown hero theme for {chapter['id']}")
    for field in ("id", "file", "progress_key"):
        values = [chapter.get(field, chapter["id"]) for chapter in chapters]
        if len(set(values)) != len(values):
            raise ValueError(f"Duplicate chapter {field}")
    if course.get("home_theme", "course") not in THEMES:
        raise ValueError("Unknown home theme")
    ids = {chapter["id"] for chapter in chapters}
    if course.get("graduation", chapters[-1]["id"]) not in ids:
        raise ValueError("graduation must refer to a chapter id")
    return course


def read_template(name, *, fragment=False):
    markup = (TEMPLATE / "templates" / name).read_text(encoding="utf-8")
    if fragment:
        # Keep the original HTML spacing. Markdown and source text are inserted later.
        markup = "".join(line.strip() for line in markup.splitlines())
    return Template(markup)


def publish(project, output, paths):
    shutil.copytree(TEMPLATE / "assets", output / "assets", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns(".DS_Store"))
    for path in paths:
        relative = Path(path)
        if relative.is_absolute() or ".." in relative.parts or not relative.parts:
            raise ValueError(f"Publish files by path relative to the project: {path}")
        source = (project / relative).resolve()
        destination = output / relative
        if not source.is_relative_to(project) or destination == output or output.is_relative_to(source):
            raise ValueError(f"Publish files from inside the project, outside the build output: {path}")
        if source.is_dir():
            shutil.copytree(source, destination, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns(".DS_Store", "__pycache__"))
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)


def build(project, course, output, node):
    short_title = escape(course.get("short_title", course["title"]))
    course_title = escape(course["title"])
    source_root = (project / course["source_root"]).resolve() if "source_root" in course else None
    page_template = read_template("page.html")
    chapter_template = read_template("chapter.html", fragment=True)
    source_template = read_template("source.html", fragment=True)
    navigator_icon = read_template("navigator-icon.svg").template.strip()
    chapters = []
    formulas = []

    def protect_math(source):
        def transform(segment):
            pattern = re.compile(r"\\\[(.*?)\\\]|\\\((.*?)\\\)", re.S)

            def replace(match):
                display = match.group(1) is not None
                tex = (match.group(1) if display else match.group(2)).strip()
                index = len(formulas)
                formulas.append({"tex": tex, "displayMode": display})
                if display:
                    return f'\n\n<div class="math-display">MATHPLACEHOLDER{index}END</div>\n\n'
                return f'<span class="math-inline">MATHPLACEHOLDER{index}END</span>'
            return pattern.sub(replace, segment)
        parts = re.split(r"(```.*?```)", source, flags=re.S)
        return "".join(part if part.startswith("```") else transform(part) for part in parts)

    def code_renderer(tokens, index, options, env):
        token = tokens[index]
        language = token.info.strip().split()[0] if token.info.strip() else "text"
        try:
            lexer = get_lexer_by_name(language)
        except ClassNotFound:
            lexer = TextLexer()
        code = highlight(token.content, lexer, HtmlFormatter(nowrap=True))
        return (f'<div class="code-block"><div class="code-head"><span>{html.escape(language.upper())}</span>'
                '<button type="button" class="copy-code" aria-label="复制代码">复制</button></div>'
                f'<pre><code class="language-{html.escape(language)}">{code}</code></pre></div>\n')

    md = MarkdownIt("commonmark", {"html": True}).enable("table")
    md.renderer.rules["fence"] = code_renderer
    for entry in course["chapters"]:
        chapter_id = entry["id"]
        filename = entry["file"]
        source = (project / "chapters" / filename).read_text(encoding="utf-8")
        if "<!-- MATH_SPACE_DIAGRAM -->" in source:
            source = source.replace("<!-- MATH_SPACE_DIAGRAM -->", coordinate_diagram())
        tokens = md.parse(protect_math(source))
        headings = []
        used_ids = {f"{chapter_id}-overview"}
        for i, token in enumerate(tokens):
            if token.type != "heading_open":
                continue
            inline = tokens[i + 1]
            explicit = HEADING_ID.search(inline.content)
            if explicit:
                inline.content = inline.content[:explicit.start()]
                inline.children = md.parseInline(inline.content)[0].children
                slug = explicit.group(1)
            else:
                slug = re.sub(r"[^a-z0-9]+", "-", inline.content.lower()).strip("-") or f"heading-{i}"
            anchor = f"{chapter_id}-{slug}"
            if anchor in used_ids:
                if explicit:
                    raise ValueError(f"Duplicate heading anchor {anchor!r} in {filename}")
                suffix = 2
                while f"{anchor}-{suffix}" in used_ids:
                    suffix += 1
                anchor = f"{anchor}-{suffix}"
            used_ids.add(anchor)
            token.attrSet("id", anchor)
            token.attrSet("data-search-heading", "true")
            headings.append({"id": anchor, "title": inline.content, "level": int(token.tag[1:])})
        if len([heading for heading in headings if heading["level"] == 1]) != 1:
            raise ValueError(f"Use exactly one level-1 heading in {filename}")
        body = md.renderer.render(tokens, md.options, {})
        body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
        chapters.append(dict(entry, file=filename.removesuffix(".md") + ".html", body=body, headings=headings))

    katex_script = """
const fs = require('fs');
const katex = require(process.argv[1]);
const formulas = JSON.parse(fs.readFileSync(0, 'utf8'));
const result = formulas.map(({tex, displayMode}) => katex.renderToString(tex, {
  displayMode, throwOnError:true, strict:'ignore', trust:false, output:'htmlAndMathml'
}));
process.stdout.write(JSON.stringify(result));
"""
    rendered = subprocess.run([node, "-e", katex_script, str(TEMPLATE / "assets/katex/katex.min.js")],
                              input=json.dumps(formulas), text=True, stdout=subprocess.PIPE, check=True)
    formulas_html = json.loads(rendered.stdout)
    # The standalone pages share a global anchor registry for cross-chapter links.
    owners = {}
    for chapter in chapters:
        body_anchors = re.findall(r'''\sid=["']([^"']+)["']''', chapter["body"])
        for anchor in [chapter["id"], f"{chapter['id']}-overview", *body_anchors]:
            if anchor in owners:
                raise ValueError(f"Duplicate anchor: {anchor}")
            owners[anchor] = chapter["file"]

    source_previews = {}

    def rewrite_links(body, current_file):
        def replace(match):
            attribute, delimiter, value = match.groups()
            target = html.unescape(value)
            parts = urlsplit(target)
            if parts.scheme or parts.netloc or parts.path.startswith("/"):
                return match.group(0)
            if parts.path:
                path = posixpath.normpath(posixpath.join("..", parts.path))
                source_file = (project / unquote(parts.path)).resolve()
                if (attribute == "href" and source_root is not None
                        and source_file.is_relative_to(source_root) and not source_file.is_relative_to(project)
                        and source_file.suffix in SOURCE_SUFFIXES):
                    if not source_file.is_file():
                        raise ValueError(f"Missing source file: {target}")
                    source_path = source_file.relative_to(source_root).as_posix()
                    preview = source_previews.setdefault(source_path, {
                        "source": source_file, "file": f"sources/{source_path}.html", "chapters": set(),
                    })
                    preview["chapters"].add(current_file)
                    path = "../" + quote(preview["file"])
            elif attribute == "href" and parts.fragment:
                owner = owners.get(unquote(parts.fragment))
                if owner is None:
                    raise ValueError(f"Unknown anchor: {target} in {current_file}")
                path = "" if owner == current_file else owner
            else:
                return match.group(0)
            value = urlunsplit(("", "", path, parts.query, parts.fragment))
            return f'{attribute}={delimiter}{escape(value)}{delimiter}'

        # Match only opening <a> and <img> tags, leaving SVG and code untouched.
        return re.sub(r'<(?:a|img)\b[^<>]*>', lambda tag: re.sub(
            r"\b(href|src)=([\"'])(.*?)\2", replace, tag.group()), body)

    for chapter in chapters:
        body = re.sub(r"MATHPLACEHOLDER(\d+)END", lambda match: formulas_html[int(match.group(1))], chapter["body"])
        body = rewrite_links(body, chapter["file"])
        chapter["body"] = re.sub(
            r'(<h[23]\b[^>]*\bid="([^"]+)"[^>]*>)(.*?)(</h[23]>)',
            lambda match: f'{match[1]}<a class="heading-anchor" href="#{match[2]}">{match[3]}</a>{match[4]}',
            body, flags=re.S,
        )

    def navigation(current_id, prefix):
        groups = {}
        for chapter in chapters:
            active = ' aria-current="page"' if chapter["id"] == current_id else ""
            link = (f'<a href="{prefix}pages/{chapter["file"]}" data-chapter-link="{chapter["id"]}"{active}>'
                    f'<span class="nav-number">{chapter["number"]}</span><span>{escape(chapter["title"])}</span></a>')
            if chapter["id"] == current_id:
                sections = f'<a href="#{chapter["id"]}-overview">概览</a>' + "".join(f'<a href="#{h["id"]}">{html.escape(h["title"])}</a>'
                                   for h in chapter["headings"] if h["level"] == 2)
                link += ('<nav class="chapter-outline" id="chapter-outline" aria-label="本章内容">'
                         f'<p>本章内容</p>{sections}</nav>')
            groups.setdefault(chapter["group"], []).append(link)
        return "".join(f'<div class="nav-group"><p class="nav-group-title">{escape(group)}</p>{"".join(links)}</div>'
                       for group, links in groups.items())

    def page(content, title, current_id="", prefix="", source_preview=False):
        position = next((f'{c["number"]} · {c["title"]}' for c in chapters if c["id"] == current_id), "课程目录")
        print_label = "打印本章 / PDF" if current_id else "打印目录 / PDF"
        if source_preview:
            position = "源码预览"
            print_label = "打印源码 / PDF"
        position_markup = (f'<a class="reading-position" id="reading-position" href="#chapter-outline" '
                           f'title="返回本章目录">{escape(position)}</a>' if current_id else
                           f'<span class="reading-position" id="reading-position">{escape(position)}</span>')
        return page_template.substitute(
            content=content, title=escape(title), current_id=current_id, prefix=prefix,
            description=escape(course["description"]), site_title=escape(course.get("site_title", course["title"])),
            course_title=course_title, navigator_icon=navigator_icon, position_markup=position_markup,
            print_label=print_label, navigation=navigation(current_id, prefix), chapter_count=len(chapters),
            footer=escape(course.get("footer", course["title"])), edition=escape(course.get("edition", "")),
        )

    publish(project, output, course.get("publish", []))
    pages = output / "pages"
    pages.mkdir(exist_ok=True)
    for i, chapter in enumerate(chapters):
        heading = re.search(r"<h1\b[^>]*>.*?</h1>", chapter["body"], re.S)
        previous = chapters[i - 1] if i else None
        following = chapters[i + 1] if i + 1 < len(chapters) else None
        pagination = []
        for neighbor, direction, caption, fallback in (
            (previous, "prev", "← 上一章", ("← 返回", "课程目录")),
            (following, "next", "下一章 →", ("完成阅读 →", "返回课程目录")),
        ):
            if neighbor:
                pagination.append(f'<a rel="{direction}" href="{neighbor["file"]}"><span>{caption}</span>'
                                  f'<strong>{escape(neighbor["number"])} · {escape(neighbor["title"])}</strong></a>')
            else:
                pagination.append(f'<a href="../index.html"><span>{fallback[0]}</span><strong>{fallback[1]}</strong></a>')
        figure_styles = escape(" ".join(chapter.get("figure_styles", [])))
        content = chapter_template.substitute(
            id=chapter["id"], number=escape(chapter["number"]), title=escape(chapter["title"]),
            short_title=short_title, group=escape(chapter["group"]), summary=escape(chapter["summary"]),
            title_heading=heading[0], body=chapter["body"][:heading.start()] + chapter["body"][heading.end():],
            hero=hero_header(chapter.get("theme", "start")),
            figure_style=f' data-figure-style="{figure_styles}"' if figure_styles else "",
            section_count=sum(heading["level"] == 2 for heading in chapter["headings"]),
            pagination="".join(pagination),
        )
        (pages / chapter["file"]).write_text(page(content, chapter["title"], chapter["id"], "../"), encoding="utf-8")

    for source_path, preview in sorted(source_previews.items()):
        destination = output / preview["file"]
        destination.parent.mkdir(parents=True, exist_ok=True)
        prefix = posixpath.relpath(".", posixpath.dirname(preview["file"])) + "/"
        source = preview["source"].read_text(encoding="utf-8")
        lexer = get_lexer_for_filename(source_path, stripnl=False, ensurenl=False)
        highlighted = highlight(source, lexer, HtmlFormatter(nowrap=True))
        lines = highlighted.splitlines()
        numbered = "\n".join(
            f'<span class="source-line" id="L{n}"><a class="source-line-number" href="#L{n}" '
            f'aria-label="第 {n} 行" data-line="{n}"></a>{line}</span>'
            for n, line in enumerate(lines, 1)
        )
        if source.endswith("\n"):
            numbered += "\n"
        backlinks = "".join(
            f'<a href="{prefix}pages/{chapter["file"]}">{chapter["number"]} · {escape(chapter["title"])}</a>'
            for chapter in chapters if chapter["file"] in preview["chapters"]
        )
        content = source_template.substitute(
            prefix=prefix, short_title=short_title, source_path=escape(source_path),
            filename=escape(preview["source"].name), line_count=len(lines),
            backlinks=backlinks, language=escape(lexer.name), numbered=numbered,
            source_line_hint=escape(course.get("source_line_hint", "点击行号可定位并分享对应位置.")),
        )
        destination.write_text(page(content, preview["source"].name, prefix=prefix, source_preview=True), encoding="utf-8")

    groups = {}
    for chapter in chapters:
        groups.setdefault(chapter["group"], []).append(
            f'<a class="chapter-card" data-chapter-card="{chapter["id"]}" href="pages/{chapter["file"]}">'
            f'<span class="card-number">{escape(chapter["number"])}<span class="card-status" aria-label="学习状态">未完成</span></span>'
            f'<h3>{escape(chapter["title"])}</h3><p>{escape(chapter["summary"])}</p><span class="card-open">进入本章 →</span></a>')
    cards = "".join(f'<section class="course-group"><h2>{escape(group)}</h2><div class="chapter-grid">{"".join(items)}</div></section>'
                    for group, items in groups.items())
    home = read_template("home.html", fragment=True).substitute(
        hero=hero_header(course.get("home_theme", "course")), short_title=short_title, course_title=course_title,
        intro=escape(course["intro"]), chapter_count=len(chapters), first_chapter=chapters[0]["file"],
        meta="".join(f'<span>{escape(item)}</span>' for item in course.get("home_meta", [])),
        reading_hint=escape(course["reading_hint"]), cards=cards,
        units_intro=escape(course.get("units_intro", "按顺序学习, 或选择感兴趣的章节. 每章包含讲解, 练习和自查, 学习进度会保存在当前浏览器.")),
    )
    (output / "index.html").write_text(page(home, "课程目录"), encoding="utf-8")
    redirect = read_template("redirect.html").substitute(course_title=course_title).rstrip("\n")
    (pages / "index.html").write_text(redirect, encoding="utf-8")
    search_index = [{"id": c["id"], "number": c["number"], "title": c["title"], "url": f'pages/{c["file"]}',
                     "headings": c["headings"], "progressKey": c.get("progress_key", c["id"])} for c in chapters]
    browser_config = {"storageKey": course["id"], "readingHint": course["reading_hint"], "graduation": course.get("graduation")}
    (output / "assets/search-index.js").write_text(
        "// Generated by build.py. An ordinary script also loads on file:// pages.\n"
        "window.STUDY_CHAPTERS = " + json.dumps(search_index, ensure_ascii=False) + ";\n"
        "window.STUDY_CONFIG = " + json.dumps(browser_config, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"Built course index + {len(chapters)} chapter pages + {len(source_previews)} source previews, {len(formulas)} LaTeX formulas")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=TEMPLATE, help="directory containing chapters and course.json")
    parser.add_argument("--config", type=Path, help="override the project's course.json")
    parser.add_argument("--output", type=Path, help="static site destination (default: PROJECT/site)")
    parser.add_argument("--node", default=shutil.which("node"), help="Node.js executable for build-time KaTeX")
    args = parser.parse_args()
    if not args.node:
        parser.error("Node.js is needed at build time. Pass --node /absolute/path/to/node.")
    project = args.project.resolve()
    output = (args.output or project / "site").resolve()
    if project.is_relative_to(output) or TEMPLATE.is_relative_to(output):
        parser.error("Use a separate build destination, such as PROJECT/site.")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("Use a new or empty build destination.")
    course = load_config(args.config or project / "course.json")
    build(project, course, output, args.node)


if __name__ == "__main__":
    main()
