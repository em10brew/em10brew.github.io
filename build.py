#!/usr/bin/env python3
"""Build the em10brew wiki: content/*.md -> site/*.html"""

import json
import re
import shutil
import sys
from datetime import date
from html import escape
from pathlib import Path
from string import Template

import markdown
import yaml
from markdown.extensions import Extension
from markdown.inlinepatterns import InlineProcessor, SimpleTagInlineProcessor
from markdown.treeprocessors import Treeprocessor
from markdown.util import AtomicString
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
SITE = ROOT / "site"
SOURCE_URL = "https://github.com/em10brew/em10brew.github.io/blob/main/content/{}.md"

# mediawiki shows a contents box from the 4th heading on
TOC_MIN = 4

warnings = 0


def warn(msg):
    global warnings
    warnings += 1
    print(f"warning: {msg}", file=sys.stderr)


# --- github markdown -> python-markdown ---------------------------------
# python-markdown wants 4-space nesting, a blank line before lists and tables,
# and only sees ``` at column 0. github needs none of that.
# code blocks are pulled out here and put back after the conversion.

ITEM = re.compile(r"([-*+]|\d{1,9}[.)])( +)(?=\S)")
RULE = re.compile(r"([-*_])( *\1){2,} *$")
FENCE = re.compile(r"(`{3,}|~{3,}) *([^\s`]*)[^`]*$")
TABLE_RULE = re.compile(r"\|? *:?-+:? *(\| *:?-+:? *)+\|?$|\| *:?-+:? *\|$")


def to_html(md, text):
    blocks = []
    html = md.convert(normalise(text, blocks))
    return re.sub(r"(?:<p>)?\ue000(\d+)\ue000(?:</p>)?", lambda m: blocks[int(m[1])], html)


def normalise(text, blocks):
    lines = text.splitlines()
    out = []
    stack = []  # content column of every list item we're inside
    kinds = {}  # depth -> is that list numbered
    blank = True
    in_item = False  # last line was an item's own text, not a paragraph under it
    loose = False  # there's been a blank line in this list
    i = 0

    def gap():
        if out and out[-1].strip():
            out.append("")

    while i < len(lines):
        line = lines[i].expandtabs(4)
        i += 1
        body = line.lstrip(" ")
        indent = len(line) - len(body)

        if not body:
            out.append("")
            blank = loose = True
            continue

        item = None if RULE.match(body) else ITEM.match(body)
        fence = FENCE.match(body)
        starts_block = item or fence or body[0] in "#>"

        depth = len(stack)
        # an unindented line right after an item still belongs to it
        if stack and indent < stack[-1] and (blank or starts_block):
            while stack and indent < stack[-1]:
                stack.pop()
            if not stack and not item:
                gap()

        pad = "    " * len(stack)
        rel = max(0, indent - (stack[-1] if stack else 0))

        if rel > 3 and (blank or not item):
            # indented code, or a wrapped line
            out.append(pad + " " * rel + body)
            in_item = in_item and not blank
            blank = False
            continue

        if fence:
            mark, lang = fence.groups()
            code = []
            close = re.compile(rf" *{re.escape(mark[0])}{{{len(mark)},}} *$")
            while i < len(lines) and not close.match(lines[i]):
                l = lines[i]
                code.append(l[min(indent, len(l) - len(l.lstrip(" "))):])
                i += 1
            i += 1
            gap()
            cls = f' class="language-{escape(lang)}"' if lang else ""
            text = "".join(escape(l, quote=False) + "\n" for l in code)
            out += [f"{pad}\ue000{len(blocks)}\ue000", ""]
            blocks.append(f"<pre><code{cls}>{text}</code></pre>")
            blank = loose = True
            continue

        if body[0] == ">":
            quote = [body]
            while i < len(lines) and lines[i].lstrip(" ").startswith(">"):
                quote.append(lines[i].lstrip(" "))
                i += 1
            inner = normalise("\n".join(re.sub(r"^> ?", "", q) for q in quote), blocks)
            gap()
            out += [f"{pad}> {l}".rstrip() for l in inner.split("\n")]
            blank = in_item = False
            continue

        if item:
            bullet, space = item.groups()
            # only "1." can cut into a paragraph, so a wrapped "2026. " can't
            if depth or blank or not bullet[0].isdigit() or bullet[:-1] == "1":
                if not depth:
                    loose = False
                numbered = bullet[0].isdigit()
                here = len(stack)
                switched = here < depth and kinds.get(here) != numbered
                if not in_item or switched or (loose and here < depth - 1):
                    gap()
                    loose = depth > 0
                kinds[here] = numbered
                width = len(space) if len(space) < 5 else 1
                stack.append(indent + len(bullet) + width)
                out.append(f"{pad}{bullet.replace(')', '.')} {body[item.end():]}")
                blank = False
                in_item = True
                continue

        # out[-1] is the header row, the gap goes above it
        if TABLE_RULE.match(body) and len(out) > 1 and "|" in out[-1] and out[-2].strip():
            out.insert(-1, "")

        out.append(pad + " " * rel + body)
        if blank or body[0] == "#":
            in_item = False
        blank = False

    return "\n".join(out)


# --- links ---------------------------------------------------------------


class Links(Treeprocessor):
    def __init__(self, md, slug, pages):
        super().__init__(md)
        self.slug, self.pages = slug, pages

    def run(self, root):
        for a in root.iter("a"):
            self.link(a)
        # tables need \| even inside code, and only the table should see the \
        for cell in (*root.iter("td"), *root.iter("th")):
            for code in cell.iter("code"):
                code.text = AtomicString(code.text.replace("\\|", "|"))
        for img in root.iter("img"):
            src = img.get("src", "")
            if not re.match(r"[a-z]+:|//", src) and not (CONTENT / src).is_file():
                warn(f"{self.slug}.md: missing image {src}")

    def link(self, a):
        href = a.get("href", "")
        if re.match(r"https?://|//", href):
            a.set("class", "external")
            return
        if not href or href[0] in "#&" or re.match(r"[a-z]+:", href):
            return
        path, hash_, frag = href.partition("#")
        page = re.fullmatch(r"(?:\./)?([\w-]+)(?:\.md)?", path)
        if page:
            a.set("href", f"{page[1]}.html{hash_}{frag}")
            if page[1] in self.pages:
                return
            a.set("class", "new")
            a.set("title", f"{page[1]} (page does not exist)")
        elif (CONTENT / path).is_file():
            return
        warn(f"{self.slug}.md: broken link {href}")


class BareUrl(InlineProcessor):
    ANCESTOR_EXCLUDES = ("a",)

    def handleMatch(self, m, data):
        url = m[0].rstrip(".,:;!?'\"*_~")
        while url.endswith(")") and url.count(")") > url.count("("):
            url = url[:-1]
        a = ElementTree.Element("a", href=url)
        a.text = AtomicString(url)
        return a, m.start(0), m.start(0) + len(url)


class Wiki(Extension):
    def __init__(self, slug, pages):
        super().__init__()
        self.slug, self.pages = slug, pages

    def extendMarkdown(self, md):
        md.inlinePatterns.register(BareUrl(r"https?://[^\s<>]+", md), "bareurl", 85)
        md.inlinePatterns.register(
            SimpleTagInlineProcessor(r"(~~)(.+?)~~", "del"), "strike", 65)
        # after inline (20), or there are no links yet
        md.treeprocessors.register(Links(md, self.slug, self.pages), "links", 1)


def github_slug(text, sep):
    return re.sub(r"[^\w\- ]", "", text.lower()).strip().replace(" ", sep)


# --- pages ---------------------------------------------------------------


def load(path):
    m = re.match(r"---\s*\n(.*?)\n---[ \t]*(?:\n|$)(.*)", path.read_text("utf-8"), re.S)
    if not m:
        sys.exit(f"error: {path.name}: no front matter")
    try:
        # BaseLoader keeps every value a string
        meta = yaml.load(m[1], Loader=yaml.BaseLoader) or {}
        order = int(meta.get("order") or 0)
    except (yaml.YAMLError, ValueError, AttributeError) as e:
        sys.exit(f"error: {path.name}: bad front matter: {e}")
    if not meta.get("title"):
        sys.exit(f"error: {path.name}: no title")
    # the title is already on the page, so skip a "# Title" that repeats it
    body = re.sub(rf"\A\s*# +{re.escape(meta['title'])} *#* *(?:\n|\Z)", "", m[2], flags=re.I)
    return {**meta, "slug": path.stem, "order": order, "body": body}


def contents_box(tokens):
    def count(ts):
        return sum(1 + count(t["children"]) for t in ts)

    def items(ts, prefix=""):
        rows = ""
        for n, t in enumerate(ts, 1):
            num = f"{prefix}{n}"
            rows += (f'<li><a href="#{t["id"]}"><span class="tocnumber">{num}</span> '
                     f'{t["name"]}</a>{items(t["children"], num + ".")}</li>\n')
        return f"<ul>\n{rows}</ul>" if rows else ""

    if count(tokens) < TOC_MIN:
        return ""
    return f'<div id="toc"><h2>Contents</h2>\n{items(tokens)}</div>\n'


def render(page, pages):
    md = markdown.Markdown(
        extensions=["tables", "sane_lists", "toc",
                    Wiki(page["slug"], pages)],
        extension_configs={"toc": {"slugify": github_slug}},
    )
    html = to_html(md, page["body"])
    if page.get("download"):
        info = json.loads((CONTENT / "install" / page["download"] / "tweaks.json").read_text("utf-8"))
        html = html.replace("{{build}}", info["build"])
        for kind in ("tweaks", "plugins"):
            html = html.replace(f"<!-- {kind} -->", choices(kind, info))
    toc = contents_box(md.toc_tokens)
    first = re.search(r"<h[1-6] id=", html)
    if toc and first:
        html = html[:first.start()] + toc + html[first.start():]
    return html


def choices(kind, info):
    """checkboxes for the download page, from the tweaks.json em10-fw's tools/tweaks.py makes"""
    names = {t["id"]: t["name"] for t in info["tweaks"]}
    rows = ""
    for c in info[kind]:
        needs = c.get("needs", [])
        state = [c["status"]] if "status" in c else []
        state += [f"needs {names[n]}" for n in needs]
        attrs = f' data-name="{escape(c["name"])}"'
        if needs:
            attrs += f' data-needs="{" ".join(needs)}"'
        note = ""
        if "wants" in c:
            attrs += f' data-wants="{escape(json.dumps(c["wants"]))}"'
            note = '<small class="missing" role="status"></small>'
        if state:
            state = f'<small>{escape(", ".join(state))}</small>'
        rows += (f'<label class="choice"><input type="checkbox" name="{kind}" value="{c["id"]}" checked{attrs}>'
                 f'<span><b>{escape(c["name"])}</b>{state or ""}</span>'
                 f'<span>{escape(c["text"])}{note}</span></label>\n')
    return (f'<fieldset>\n<legend><label><input type="checkbox" id="all-{kind}" checked> '
            f'{kind.capitalize()}</label></legend>\n{rows}</fieldset>')


def box(title, links):
    rows = "\n".join(f"<li{cls}><a{attrs}>{escape(text)}</a></li>"
                     for text, attrs, cls in links)
    return (f'<div class="portlet">\n<h3>{escape(title)}</h3>\n'
            f'<div class="pBody"><ul>\n{rows}\n</ul></div>\n</div>')


def sidebar(nav, pages, current):
    boxes = []
    for section in nav["sections"]:
        links = []
        for p in sorted(pages.values(), key=lambda p: (p["order"], p["title"])):
            if p.get("section") == section:
                here = p["slug"] == current
                links.append((p["title"],
                              f' href="{p["slug"]}.html"' + ' aria-current="page"' * here,
                              ' class="active"' * here))
        if links:
            boxes.append(box(section, links))
    for title, links in (nav.get("external") or {}).items():
        boxes.append(box(title, [(l["label"], f' href="{escape(l["url"])}"', "")
                                 for l in links]))
    return "\n".join(boxes)


def flow(page, pages):
    buttons = ""
    for key, text in (("prev", "&lt;- {}"), ("next", "{} -&gt;")):
        slug = page.get(key)
        if not slug:
            continue
        if slug not in pages:
            warn(f'{page["slug"]}.md: {key} page "{slug}" does not exist')
            continue
        label = text.format(escape(pages[slug]["title"]))
        buttons += f'<a class="{key}" rel="{key}" href="{slug}.html">{label}</a>\n'
    return f'<div id="flow">\n{buttons}</div>' if buttons else ""


def clean():
    # dotfiles stay, so site/ can be a gh-pages worktree
    SITE.mkdir(exist_ok=True)
    for p in SITE.iterdir():
        if p.name.startswith("."):
            continue
        if p.is_dir() and not p.is_symlink():
            shutil.rmtree(p)
        else:
            p.unlink()


def main():
    nav = yaml.safe_load((ROOT / "nav.yml").read_text("utf-8"))
    template = Template((ROOT / "template.html").read_text("utf-8"))
    pages = {p.stem: load(p) for p in sorted(CONTENT.glob("*.md"))}

    for p in pages.values():
        if p.get("section") not in nav["sections"]:
            warn(f'{p["slug"]}.md: section "{p.get("section", "")}" is not in nav.yml, '
                 "so the page is not in the sidebar")

    today = date.today()
    clean()
    for slug, page in pages.items():
        (SITE / f"{slug}.html").write_text(template.substitute(
            site=escape(nav["title"]),
            title=escape(page["title"]),
            slug=slug,
            source=SOURCE_URL.format(slug),
            sidebar=sidebar(nav, pages, slug),
            content=render(page, pages),
            flow=flow(page, pages),
            date=f"{today.day} {today:%B %Y}",
        ), "utf-8")
        print(f"site/{slug}.html")

    for css in ("tokens.css", "style.css"):
        shutil.copy(ROOT / css, SITE)
    shutil.copytree(ROOT / "fonts", SITE / "fonts")
    shutil.copy(ROOT / "logo/favicon.svg", SITE)
    for f in CONTENT.rglob("*"):
        if f.is_file() and f.suffix != ".md":
            dest = SITE / f.relative_to(CONTENT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(f, dest)

    print(f"{len(pages)} pages, {warnings} warnings")
    _domain_files()




def _domain_files():
    (SITE / "CNAME").write_text("em10.adabit.org\n")
    (SITE / ".nojekyll").write_text("")

if __name__ == "__main__":
    main()
