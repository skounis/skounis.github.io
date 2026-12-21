# koun.is

The source of [koun.is](https://koun.is/), built with [Zensical](https://zensical.org/).

| Path | What it is |
| --- | --- |
| `docs/index.md` | Home page text |
| `docs/blog/` | One folder per article, written by the script below. Don't edit the articles here |
| `docs/.well-known/`, `docs/schemas/` | Files that other apps use. Never change their addresses |
| `scripts/publish_article.py` | Builds an article from its Obsidian note |
| `overrides/home.html`, `home-content.html` | The home page's own template. It doesn't use Zensical's theme |
| `overrides/main.html`, `blog-style.html` | Every other page: Zensical's own theme, including header, search and footer, styled to match the home page. Its menu and footer links are in `zensical.toml` |
| `overrides/terminal.html`, `terminal.js` | The Terminal button, shared by both |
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

It writes the article and the list on the blog page, and leaves out the private working notes. It stops if it finds a private link, an email address, a personal folder path or an API key, or if inline code is too long and needs its own block. Add `--check` to compare without writing. Then open a pull request.

The menu shows Blog on every page except the home page, on purpose.

Merging to `master` publishes the site through GitHub Actions.

The earlier Jekyll site is in the `archive/pre-redesign` branch.
