# From Maintainers

This directory contains maintainer-authored posts published on the governance site. Add a Markdown file with a lowercase, hyphen-separated filename, for example `why-a-design-choice.md`. The filename becomes the URL. Files in this directory are published when changes reach the default branch. Keep drafts elsewhere.

Each post must begin with YAML front matter:

```yaml
---
title: "A descriptive title"
author: "Maintainer name"
date: 2026-12-13
description: "A short summary for the listing and search engines."
---

The post begins here. Use Markdown headings, links, lists, code blocks and tables.
```

Do not repeat the title as a level-one heading: the site generates it from `title`. Link to related proposals, decisions, and specifications where relevant. Put shared images in `assets/governance/` and reference them with a relative Markdown path. Explain whether the post covers an open question, proposal, or decision; individual posts do not themselves establish project policy.

The GitHub Pages workflow validates and renders the site on pushes to `main`. To preview locally, install `requirements.txt`, then run `python scripts/generate_site.py`; output is written to `_site/`.
