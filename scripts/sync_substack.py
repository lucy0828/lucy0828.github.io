"""Pull new posts from the Substack RSS feed into _posts/ as link posts.

Reads `substack_url` from _config.yml. Each Substack post becomes a Markdown
file whose `substack:` field points at the original, so the blog lists it and
links readers to Substack. Existing files are never overwritten, so you can
edit an imported post by hand.
"""
import email.utils
import html
import pathlib
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
POSTS = ROOT / "_posts"


def config_value(key):
    for line in (ROOT / "_config.yml").read_text().splitlines():
        m = re.match(rf"^{key}:\s*\"?([^\"#]*)\"?", line)
        if m:
            return m.group(1).strip()
    return ""


def slugify(text):
    text = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return text[:60].rstrip("-") or "post"


def yaml_str(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    base = config_value("substack_url").rstrip("/")
    if not base:
        print("substack_url is empty in _config.yml; nothing to sync.")
        return 0
    req = urllib.request.Request(base + "/feed", headers={"User-Agent": "Mozilla/5.0 (site-sync)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = resp.read()
    try:
        root = ET.fromstring(body)
    except ET.ParseError:
        # Substack redirects /feed to the author profile until the publication has posts.
        print("No RSS feed at", base + "/feed", "yet (no published posts?); nothing to sync.")
        return 0

    POSTS.mkdir(exist_ok=True)
    known = set()
    for f in POSTS.glob("*.md"):
        m = re.search(r"^substack:\s*\"?([^\"\n]+)", f.read_text(), re.M)
        if m:
            known.add(m.group(1).strip().rstrip("/"))

    added = 0
    for item in root.iter("item"):
        link = (item.findtext("link") or "").strip().rstrip("/")
        title = html.unescape((item.findtext("title") or "").strip())
        if not link or not title or link in known:
            continue
        date = email.utils.parsedate_to_datetime(item.findtext("pubDate"))
        desc = html.unescape(re.sub(r"<[^>]+>", "", item.findtext("description") or "")).strip()
        path = POSTS / f"{date:%Y-%m-%d}-{slugify(title)}.md"
        if path.exists():
            continue
        path.write_text(
            "---\n"
            "layout: post\n"
            f"title: {yaml_str(title)}\n"
            f"date: {date:%Y-%m-%d %H:%M:%S %z}\n"
            f"description: {yaml_str(desc)}\n"
            f"substack: {link}\n"
            "external: true\n"
            "---\n\n"
            f"{desc}\n"
        )
        print("added", path.name)
        added += 1
    print(f"{added} new post(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
