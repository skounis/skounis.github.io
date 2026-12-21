# koun.is

The source of [koun.is](https://koun.is/), built with [Zensical](https://zensical.org/).

| Path | What it is |
| --- | --- |
| `docs/index.md` | Home page text |
| `docs/blog/` | One folder per article, written by the script below. Don't edit the articles here |
| `docs/.well-known/`, `docs/schemas/` | Files that other apps use. Never change their addresses |
| `scripts/publish_article.py` | Builds an article from its Obsidian note |
| `overrides/` | Page templates and styles |
| `zensical.toml` | Site settings |

## Build it locally

```bash
uv venv --python 3.12 .venv
uv pip install -r requirements.txt
.venv/bin/zensical serve
```

## Publish or update an article

The source of each article is a note in my Obsidian vault. Change the note, then run:

```bash
.venv/bin/python scripts/publish_article.py "/path/to/note.md"
```

It writes the article and the list on the blog page, and leaves out the private working notes. It stops if it finds a private link, an email address, a personal folder path or an API key. Add `--check` to compare without writing. Then open a pull request.

The menu shows Blog on every page except the home page, on purpose. Article styles live in `overrides/article-style.html` and load only on article pages.

Merging to `master` publishes the site through GitHub Actions.

The earlier Jekyll site is in the `archive/pre-redesign` branch.
