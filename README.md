# Blog Engine

> Project #37 - [Manzi's 100 GitHub Projects Roadmap](https://github.com/Manzi-ol)

A tiny file-based blog. Write Markdown files with front matter, drop them in
`posts/`, and the site handles the index, tags, post pages and RSS feed.

## Features

- Markdown posts with simple YAML-style front matter
- Index page sorted by date
- Tag pages
- Individual post pages with rendered Markdown
- Reading time estimate
- RSS 2.0 feed at `/feed.xml`
- No database: posts are files, so Git is your CMS
- Custom 404 page

## Install and run

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate      # macOS / Linux
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000.

## Write a post

Create `posts/my-first-post.md`:

```markdown
---
title: My first post
date: 2026-12-05
tags: python, flask, meta
summary: Why I am building 100 projects in public.
---

## Hello

This is **Markdown**. Code fences, tables and lists all work.
```

The file name becomes the URL slug: `/post/my-first-post`.

## Test

```bash
python -m unittest -v
```

Tests point `BLOG_DIR` at a temporary folder and check the index, a post, a tag
page, the feed and 404 handling.

## Layout

| File | Purpose |
|------|---------|
| `app.py` | Front matter parser, routes and RSS |
| `templates/` | Index, post and 404 pages |
| `static/style.css` | Styling |
| `posts/` | Markdown content |
| `test_app.py` | Tests |

---

Built by [Manzi](https://github.com/Manzi-ol) - Phase 2: Real Projects.

## Deploy

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/Manzi-ol/blog-engine)

The repo ships a `render.yaml` blueprint, a `Procfile`, and a `Dockerfile`, so it can run on any container host:

```bash
docker build -t blog-engine .
docker run -p 8000:8000 -e PORT=8000 blog-engine
```

Static hosting: https://manzi-ol.github.io/
