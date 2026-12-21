# koun.is

The source of [koun.is](https://koun.is/), built with [Zensical](https://zensical.org/).

| Path | What it is |
| --- | --- |
| `docs/index.md` | Home page text |
| `docs/blog/` | The blog, built with Zensical's blog plugin. The script below writes `posts/`, so don't edit the articles here |
| `docs/.well-known/`, `docs/schemas/` | Files that other apps use. Never change their addresses |
| `scripts/publish_article.py` | Builds an article from its Obsidian note |
| `overrides/home.html`, `home-content.html` | The home page's own template. It doesn't use Zensical's theme |
| `docs/stylesheets/extra.css` | Colours and fonts of every other page. The layout there is Zensical's own, so change only style |
| `overrides/main.html` | Adds the link preview tags to those pages, nothing else |
| `overrides/terminal.html`, `terminal-script.html` | The home page's Terminal button |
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

It writes the article and leaves out the private working notes. Zensical builds the list of articles itself, with the note's `description` as the summary. It stops if it finds a private link, an email address, a personal folder path or an API key, or if inline code is too long and needs its own block. Add `--check` to compare without writing. Then open a pull request.

The menu shows Blog on every page except the home page, on purpose.

Merging to `master` publishes the site through GitHub Actions.

The earlier Jekyll site is in the `archive/pre-redesign` branch.
