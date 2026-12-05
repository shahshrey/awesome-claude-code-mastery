"""Render README.MD to a single-page site in _site/ for GitHub Pages."""
import html
import pathlib
import re
import unicodedata

import cmarkgfm
from cmarkgfm.cmark import Options

REPO = "shahshrey/awesome-claude-code-mastery"
SITE = "https://shahshrey.github.io/awesome-claude-code-mastery/"
TITLE = "Awesome Claude Code Mastery"
DESC = (
    "Curated Claude Code resources: official docs, skills, plugins, subagents, "
    "hooks, MCP servers, SDKs and tutorials. Every entry is official, has 40+ "
    "stars, or is well established."
)

CSS = """
:root{color-scheme:light dark}
body{margin:0;font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;background:#fff;color:#1f2328}
main{max-width:980px;margin:0 auto;padding:24px 20px 64px}
a{color:#0969da}
img{max-width:100%}
table{border-collapse:collapse;display:block;overflow-x:auto}
th,td{border:1px solid #d0d7de;padding:6px 12px;vertical-align:top}
tr:nth-child(2n){background:#f6f8fa}
blockquote{margin:0;padding:0 1em;color:#59636e;border-left:4px solid #d0d7de}
code{background:#eff1f3;padding:.1em .35em;border-radius:4px}
h2{border-bottom:1px solid #d0d7de;padding-bottom:.3em;margin-top:2em}
@media (prefers-color-scheme:dark){body{background:#0d1117;color:#e6edf3}a{color:#4493f8}th,td{border-color:#30363d}tr:nth-child(2n){background:#161b22}blockquote{color:#9198a1;border-color:#30363d}code{background:#262c36}h2{border-color:#30363d}}
"""


def slug(text: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", "", text)).strip().lower()
    kept = "".join(
        c for c in text
        if unicodedata.category(c)[0] in "LMN" or unicodedata.category(c) == "Pc" or c in "- "
    )
    return kept.replace(" ", "-")


def add_heading_ids(body: str) -> str:
    seen: dict[str, int] = {}

    def repl(m: re.Match) -> str:
        level, inner = m.group(1), m.group(2)
        base = slug(inner)
        n = seen.get(base, 0)
        seen[base] = n + 1
        anchor = base if n == 0 else f"{base}-{n}"
        return f'<h{level} id="{anchor}">{inner}</h{level}>'

    return re.sub(r"<h([1-6])>(.*?)</h\1>", repl, body, flags=re.S)


def main() -> None:
    md = pathlib.Path("README.MD").read_text(encoding="utf-8")
    body = cmarkgfm.github_flavored_markdown_to_html(md, options=Options.CMARK_OPT_UNSAFE)
    body = add_heading_ids(body)
    body = body.replace('href="CONTRIBUTING.md"', f'href="https://github.com/{REPO}/blob/main/CONTRIBUTING.md"')
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}: Claude Code resources, skills, plugins, MCP and more</title>
<meta name="description" content="{html.escape(DESC)}">
<link rel="canonical" href="{SITE}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{html.escape(DESC)}">
<meta property="og:url" content="{SITE}">
<meta name="twitter:card" content="summary">
<style>{CSS}</style>
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""
    out = pathlib.Path("_site")
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    fav = pathlib.Path("favicon.svg")
    if fav.exists():
        (out / "favicon.svg").write_bytes(fav.read_bytes())
    (out / ".nojekyll").write_text("")


if __name__ == "__main__":
    main()
