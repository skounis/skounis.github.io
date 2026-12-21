# koun.is

The source of [koun.is](https://koun.is/), built with [Zensical](https://zensical.org/).

| Path | What it is |
| --- | --- |
| `docs/index.md` | Home page text |
| `docs/.well-known/`, `docs/schemas/` | Files that other apps use. Never change their addresses |
| `overrides/` | Page templates and styles |
| `zensical.toml` | Site settings |

## Build it locally

```bash
uv venv --python 3.12 .venv
uv pip install -r requirements.txt
.venv/bin/zensical serve
```

Pushing to `master` publishes the site through GitHub Actions.

The earlier Jekyll site is in the `archive/pre-redesign` branch.
