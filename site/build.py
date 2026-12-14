#!/usr/bin/env python3
"""Build the study notes into a static site.

Usage: python3 site/build.py [output_dir]   (default: _site)

- Every .md file in the repo is converted, except the ones in EXCLUDE.
- Relative .md links become .html links; anchors are checked against the
  target page's real heading ids and explicit <a id> anchors.
- Heading ids follow GitHub's slug rules, so links written for the GitHub
  view of the repo keep working here.
- The order of links on index.md defines the previous/next navigation.
- The build fails if an internal link or anchor does not resolve.
"""

import html
import os
import posixpath
import re
import shutil
import sys
from pathlib import Path

from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin
from mdit_py_plugins.tasklists import tasklists_plugin

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"
EXCLUDE = {"CLAUDE.md", "CHANGELOG.md"}
STATIC_DIRS = ["notes/images"]
REPO = os.environ.get("GITHUB_REPOSITORY", "sukarth/ib-cs-case-study-2027")
SITE_TITLE = "IB CS case study 2027"

NAV = [
    ("Start", "index.md"),
    ("Exam format", "notes/exam-format.md"),
    ("Full summary", "README.md"),
    ("Glossary", "notes/glossary.md"),
]


def github_slug(text: str) -> str:
    """GitHub-style heading slug: lowercase, drop punctuation, spaces to hyphens."""
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def make_parser() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": True, "linkify": False})
    md.enable(["table", "strikethrough"])
    md.use(anchors_plugin, min_level=1, max_level=6, slug_func=github_slug)
    md.use(tasklists_plugin)

    default_fence = md.renderer.rules["fence"]

    def fence(self, tokens, idx, options, env):
        token = tokens[idx]
        if token.info.strip() == "mermaid":
            return '<pre class="mermaid">%s</pre>\n' % html.escape(token.content)
        return default_fence(tokens, idx, options, env)

    md.add_render_rule("fence", fence)
    return md


def is_external(href: str) -> bool:
    return bool(re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", href)) or href.startswith("//")


def page_files() -> list[str]:
    out = []
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if rel.split("/")[0] in {"_site", ".git", "node_modules"}:
            continue
        if path.name in EXCLUDE:
            continue
        out.append(rel)
    return out


def anchors_of(tokens, source: str) -> set[str]:
    ids = {t.attrGet("id") for t in tokens if t.type == "heading_open" and t.attrGet("id")}
    ids |= set(re.findall(r'<a\s+id="([^"]+)"', source))
    return ids


def title_of(tokens, fallback: str) -> str:
    for i, t in enumerate(tokens):
        if t.type == "heading_open" and t.tag == "h1":
            return tokens[i + 1].content
    return fallback


def rel_url(from_page: str, to_page: str) -> str:
    start = posixpath.dirname(from_page) or "."
    return posixpath.relpath(to_page, start)


def html_name(md_path: str) -> str:
    return md_path[:-3] + ".html"


def main() -> int:
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "_site"
    template = (SITE_DIR / "template.html").read_text(encoding="utf-8")
    files = page_files()
    md = make_parser()

    parsed = {}
    for rel in files:
        source = (ROOT / rel).read_text(encoding="utf-8")
        env: dict = {}
        tokens = md.parse(source, env)
        parsed[rel] = (source, tokens)

    anchors = {rel: anchors_of(tokens, source) for rel, (source, tokens) in parsed.items()}
    errors: list[str] = []

    # Reading order: links in index.md, first occurrence only.
    order: list[str] = []
    for tok in parsed["index.md"][1]:
        for child in tok.children or []:
            if child.type == "link_open":
                href = child.attrGet("href") or ""
                if is_external(href) or href.startswith("#"):
                    continue
                target = posixpath.normpath(href.split("#")[0])
                if target.endswith(".md") and target in parsed and target not in order:
                    order.append(target)

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    for rel, (source, tokens) in parsed.items():
        page_dir = posixpath.dirname(rel)

        def resolve(href: str, attr_owner: str) -> str:
            if is_external(href) or href.startswith("/"):
                return href
            path, _, frag = href.partition("#")
            if not path:
                if frag and frag not in anchors[rel]:
                    errors.append(f"{rel}: missing anchor #{frag}")
                return href
            target = posixpath.normpath(posixpath.join(page_dir, path))
            if target.endswith(".md"):
                if target not in parsed:
                    if (ROOT / target).exists():
                        return href  # excluded file; leave as-is
                    errors.append(f"{rel}: broken link {href}")
                    return href
                if frag and frag not in anchors[target]:
                    errors.append(f"{rel}: {href} has no anchor #{frag}")
                new = rel_url(rel, html_name(target))
                return new + ("#" + frag if frag else "")
            if not (ROOT / target).exists():
                errors.append(f"{rel}: missing file {href}")
            return href

        for tok in tokens:
            for child in tok.children or []:
                if child.type == "link_open":
                    child.attrSet("href", resolve(child.attrGet("href") or "", "link"))
                elif child.type == "image":
                    resolve(child.attrGet("src") or "", "image")

        body = md.renderer.render(tokens, md.options, {})
        title = title_of(tokens, rel)
        page_title = SITE_TITLE if rel == "index.md" else f"{title} | {SITE_TITLE}"

        nav_html = "".join(
            '<a href="%s"%s>%s</a>'
            % (
                rel_url(rel, html_name(path)),
                ' aria-current="page"' if path == rel else "",
                label,
            )
            for label, path in NAV
        )

        pager = ""
        if rel in order:
            i = order.index(rel)
            parts = []
            if i > 0:
                prev = order[i - 1]
                parts.append(
                    '<a class="prev" href="%s">Previous: %s</a>'
                    % (rel_url(rel, html_name(prev)), html.escape(title_of(parsed[prev][1], prev)))
                )
            if i + 1 < len(order):
                nxt = order[i + 1]
                parts.append(
                    '<a class="next" href="%s">Next: %s</a>'
                    % (rel_url(rel, html_name(nxt)), html.escape(title_of(parsed[nxt][1], nxt)))
                )
            pager = '<nav class="pager" aria-label="Reading order">%s</nav>' % "".join(parts)

        page = (
            template.replace("{{title}}", html.escape(page_title))
            .replace("{{css}}", rel_url(rel, "assets/style.css"))
            .replace("{{nav}}", nav_html)
            .replace("{{home}}", rel_url(rel, "index.html"))
            .replace("{{site_title}}", SITE_TITLE)
            .replace("{{content}}", body)
            .replace("{{pager}}", pager)
            .replace("{{edit_url}}", f"https://github.com/{REPO}/blob/main/{rel}")
        )
        dest = out_dir / html_name(rel)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")

    (out_dir / "assets").mkdir(exist_ok=True)
    shutil.copy(SITE_DIR / "style.css", out_dir / "assets" / "style.css")
    for static in STATIC_DIRS:
        src = ROOT / static
        if src.exists():
            shutil.copytree(src, out_dir / static)
    (out_dir / ".nojekyll").write_text("")

    unlisted = [f for f in files if f not in order and f not in {"index.md"}]
    if unlisted:
        print("Not in the reading order on index.md (still built):", ", ".join(unlisted))

    if errors:
        print("Link errors:")
        for e in sorted(set(errors)):
            print("  " + e)
        return 1
    print(f"Built {len(files)} pages into {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
