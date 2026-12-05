# Contribution Guide

[![Open Source Love](https://firstcontributions.github.io/open-source-badges/badges/open-source-v1/open-source.svg)](https://github.com/firstcontributions/open-source-badges) [![Pull Requests Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat)](https://makeapullrequest.com)

Thank you for your interest in contributing to **Awesome Claude Code Mastery**! 🎉

## Contents

- [Resource Guidelines](#resource-guidelines)
- [The inclusion bar](#the-inclusion-bar)
- [Adding a Resource](#adding-a-resource)
- [Emoji Legend](#emoji-legend)
- [Pull Request Guidelines](#pull-request-guidelines)
- [Contributing to the Website](#contributing-to-the-website)

## Resource Guidelines

Before adding a resource, please ensure it meets the following criteria.

### The inclusion bar

A resource is added only if it is one of these:

1. **Official** - published by Anthropic, or by the vendor of the product it covers (for example the Kling AI plugin for Kling).
2. **40+ GitHub stars** - for repositories. Check the live star count when you open the PR.
3. **Well established** - a long-running, widely used site, course, or tool that is not a GitHub repo, or a repo with a large real user base that is not reflected in its stars. Explain why in the PR.

A PR that does not meet the bar yet is closed with a note. You are welcome to open it again when the project reaches 40+ stars or has grown. Rows are also removed later if a repo drops below the bar without being official or well established, is archived, or its link dies.

### ✅ Accepted Resources

1. **High-quality content** - Tutorials, documentation, tools, courses, or guides that provide genuine value
2. **Claude Code related** - Must be directly related to Claude Code, MCP, Agent SDK, or related Anthropic tools
3. **Accessible** - Free resources are preferred; paid content should be clearly marked
4. **Up-to-date** - Resources should be current and actively maintained when applicable
5. **Original source** - Link to the original source when possible

### ❌ Not Accepted

1. **Single blog posts** unless they are comprehensive guides or include unique insights
2. **Promotional content** without substantial educational value
3. **Duplicate resources** - Check if the resource already exists
4. **Broken links** - Ensure all links are working
5. **Twitter/X accounts, YouTube channels** (individual videos/playlists are fine)
6. **Content with licensing issues**
7. **Resources in languages other than English** (unless exceptionally valuable)

## Adding a Resource

### Quick Add (GitHub Web UI)

1. Go to the [README.MD](https://github.com/shahshrey/awesome-claude-code-mastery/blob/main/README.MD)
2. Click the edit icon (pencil) at the top right
3. Find the appropriate category for your resource
4. Add your resource in the correct format (see below)
5. Create a Pull Request with a descriptive title

### Resource Format

**For links:**
```markdown
- :emoji: [Resource Title](https://example.com/resource-link)
```

**For repositories (in tables):**
```markdown
| :wrench: [owner/repo-name](https://github.com/owner/repo-name) | Stars count | Brief description |
```

### Formatting Rules

1. **Alphabetical order** - Add resources in alphabetical order within their category
2. **One resource per line** - Each resource should be on its own line
3. **Consistent emoji usage** - Use the appropriate emoji (see legend below)
4. **Live star count** - Put the current number in the Stars column (for example `412`, or `2.3k+` above 1,000)
5. **Brief descriptions** - Keep descriptions concise and informative
6. **No trailing slashes** - URLs should not end with `/`

## Emoji Legend

Use the appropriate emoji to categorize your resource:

| Emoji | Code | Description |
|-------|------|-------------|
| 📁 | `:file_folder:` | Documentation |
| 📚 | `:books:` | Course, book, or collection of resources |
| 📗 | `:green_book:` | Article or written tutorial |
| 🎬 | `:clapper:` | Video resource (YouTube, video course, etc.) |
| 🔧 | `:wrench:` | Tool or utility |
| 💡 | `:bulb:` | Community resource or discussion |

## Pull Request Guidelines

1. **Descriptive title** - e.g., "Add: Claude Code Tutorial by Author Name"
2. **One category per PR** - If adding to multiple categories, consider separate PRs
3. **Fill out the PR template** - Provide all requested information
4. **Check for duplicates** - Search the README before submitting
5. **Test your links** - Ensure all links are working

### PR Title Format

- `Add: [Resource Name]` - For new resources
- `Update: [Resource Name]` - For updating existing resources
- `Fix: [Description]` - For fixing broken links or typos
- `Remove: [Resource Name]` - For removing outdated resources

## Contributing to the Website

The website at https://shahshrey.github.io/awesome-claude-code-mastery/ is generated from `README.MD` by `scripts/build_site.py` and published by the Deploy Pages workflow on every change to the README. To change the content, edit `README.MD`. To change the page itself, edit `scripts/build_site.py` and run it locally with `pip install cmarkgfm && python scripts/build_site.py`.

---

## Questions?

If you have any questions, feel free to:

1. Open an issue for discussion
2. Join discussions in the [r/ClaudeAI](https://reddit.com/r/ClaudeAI) subreddit
3. Reach out via the issue tracker

**Thank you for contributing!** 🙏

