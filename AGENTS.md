# AGENTS.md

A curated list of Claude Code resources. The list is one file, `README.MD`, which is also published as a [website](https://shahshrey.github.io/awesome-claude-code-mastery/).

## Layout

- `README.MD`: the whole list. The extension is uppercase, and the workflows and the build script depend on that.
- `CONTRIBUTING.md`: the inclusion bar, entry format, emoji legend and pull request titles. Read it before you add or change an entry.
- `scripts/build_site.py`: turns `README.MD` into `_site/` (gitignored). The page's HTML and CSS are in this file.
- `repos.json`: saved GitHub data (stars, archived, last push) for listed repositories. No script or workflow reads it.

## Checks

There are no unit tests. Run these from the repository root:

```bash
# Build the site
uv run --no-project --with cmarkgfm python scripts/build_site.py

# Check links (needs lychee: https://github.com/lycheeverse/lychee)
lychee --no-progress --max-retries 2 --accept '100..=103,200..=299,403,429' --exclude '^https://github\.com/[^/]+/[^/]+/stargazers$' ./README.MD
```

If the link check fails, run it on `main` too, to see whether your change caused it. 403 and 429 count as a pass, so open those pages yourself. In CI, dead links do not fail the check, and the step that should open an issue for them does not run. Read the job log or run the command yourself.

## Rules

- Add one resource per pull request, in alphabetical order within its section, in the same format as its neighbors.
- Check the inclusion bar and the live star count yourself. Do not copy either from the submission.
- Search `README.MD` for the link before you add it. No duplicates, and no trailing slash on URLs.
- If you rename a heading, update its link in the Contents list.
- A push to `main` that changes `README.MD`, `scripts/build_site.py` or `favicon.svg` deploys the website.
