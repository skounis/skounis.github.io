"""Build a blog article from its Obsidian note. The note is the source.

    .venv/bin/python scripts/publish_article.py "/path/to/note.md"          write it
    .venv/bin/python scripts/publish_article.py --check "/path/to/note.md"  compare only

The note needs these properties: slug, title, subtitle, description, published.
Everything from "# Working notes" on stays private. A mermaid diagram becomes a
picture when this comment follows it, with the picture in a folder named after
the slug, next to the note:

    %% figure: file.svg | description for screen readers | caption %%
"""
import hashlib, html, re, sys
from pathlib import Path

import yaml

BLOG = Path(__file__).resolve().parent.parent / "docs" / "blog"
MONTHS = "January February March April May June July August September October November December".split()


def stop(message):
    sys.exit(f"Stopped, nothing written: {message}")


def label(day):
    return f"{day.day} {MONTHS[day.month - 1]} {day.year}"


def quoted(text):
    return '"' + str(text).replace("\\", "\\\\").replace('"', '\\"') + '"'


def curly(text):
    """Curly quotes in the prose. Code and links keep straight ones."""
    out = []
    for part in re.split(r"(```.*?```|`[^`\n]*`|\]\([^)]*\)|<figure>.*?</figure>)", text, flags=re.S):
        if not part.startswith(("`", "](", "<figure>")):
            part = re.sub(r"(?<=\w)'(?=\w)", "’", part)
            part = re.sub(r'(^|[\s(\[>*])"(?=\S)', r"\1“", part, flags=re.M).replace('"', "”")
        out.append(part)
    return "".join(out)


def build(note):
    text = note.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        stop("the note has no properties")
    meta, body = yaml.safe_load(match[1]), match[2]
    missing = [k for k in ("slug", "title", "subtitle", "description", "published") if not meta.get(k)]
    if missing:
        stop("missing properties: " + ", ".join(missing))
    slug = meta["slug"]
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        stop("the slug may only have small letters, digits and dashes")
    if "\n# Working notes" not in body:
        stop('no "# Working notes" heading, so the private part is not marked')

    body = body.split("\n# Working notes")[0].strip()
    body = re.sub(r"\n+---$", "", body)
    heading = f"# {meta['title']}\n\n**{meta['subtitle']}**\n"
    if not body.startswith(heading):
        stop("the note must start with the title and the bold subtitle from its properties")
    body = body[len(heading):].strip()

    files = {}

    def figure(m):
        name, alt, caption = (p.strip() for p in m[1].split("|"))
        picture = note.parent / slug / name
        if not picture.is_file():
            stop(f"picture not found: {slug}/{name}")
        files[name] = picture.read_bytes()
        version = hashlib.sha256(files[name]).hexdigest()[:8]
        return (f'<figure><img src="{name}?v={version}" alt="{html.escape(alt)}" loading="lazy">'
                f"<figcaption>{html.escape(caption)}</figcaption></figure>")

    body = re.sub(r"```mermaid\n(?:(?!```).)*```\s*%% figure:(.*?)%%", figure, body, flags=re.S)
    for pattern, what in ((r"```mermaid", "a diagram without a figure comment"), (r"\[\[", "a link to a private note"),
                          (r"%%", "a private comment"), (r"\bTODO\b", "a TODO"),
                          (r"/Users/(?!YOUR_USER)", "a personal folder path"),
                          (r"[\w.+-]+@[\w-]+\.\w+", "an email address"), (r"\bsk-\w{8,}", "an API key")):
        if re.search(pattern, body):
            stop("the public part contains " + what)
    prose = re.sub(r"^```.*?^```", "", body, flags=re.S | re.M)
    for code in re.findall(r"`([^`\n]+)`", prose):
        if len(code) > 30:
            stop(f"this inline code is too long to read in a sentence, give it its own block: {code}")

    day = meta["published"]
    page = f"""---
article: true
title: {quoted(curly(meta['title']))}
subtitle: {quoted(meta['subtitle'])}
description: {quoted(curly(meta['description']))}
date: {day}
date_label: {label(day)}
---

{curly(body)}
"""
    files["index.md"] = page.encode("utf-8")
    return slug, files


def blog_list(slug, page):
    """The list on the blog page, newest first, built from the articles."""
    pages = {p.parent.name: p.read_text(encoding="utf-8") for p in BLOG.glob("*/index.md")}
    pages[slug] = page
    items = sorted(((name, yaml.safe_load(t.split("---\n")[1])) for name, t in pages.items()),
                   key=lambda i: str(i[1]["date"]), reverse=True)
    rows = "".join(f"  - title: {quoted(m['title'])}\n    subtitle: {quoted(m['subtitle'])}\n    date: {m['date']}\n"
                   f"    date_label: {m['date_label']}\n    path: {name}/\n" for name, m in items)
    current = (BLOG / "index.md").read_text(encoding="utf-8")
    return re.sub(r"articles:\n.*?(?=---\n)", lambda _: "articles:\n" + rows, current, flags=re.S)


def main():
    args = sys.argv[1:]
    check = "--check" in args
    args = [a for a in args if a != "--check"]
    if len(args) != 1:
        sys.exit(__doc__)
    slug, files = build(Path(args[0]).expanduser())
    targets = {BLOG / slug / name: data for name, data in files.items()}
    targets[BLOG / "index.md"] = blog_list(slug, files["index.md"].decode("utf-8")).encode("utf-8")
    changed = [p for p, data in targets.items() if not p.is_file() or p.read_bytes() != data]
    if not changed:
        print("In sync: the site matches the note.")
        return
    for path in changed:
        print(("Differs: " if check else "Wrote: ") + str(path.relative_to(BLOG.parent.parent)))
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(targets[path])
    if check:
        sys.exit(1)


main()
