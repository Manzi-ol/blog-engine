---
title: Welcome to the blog engine
date: 2026-12-05
tags: meta, flask, python
summary: A first post to prove the engine works end to end.
---

## Why a file-based blog?

Because the content is already Markdown, and Git already tracks changes. There is
no admin panel to secure and no database to back up.

### What this engine does

- Parses front matter
- Renders Markdown with tables and fenced code
- Sorts posts by date
- Exposes tags and an RSS feed

```python
meta, body = parse_front_matter(text)
html = markdown.markdown(body)
```

That is the whole trick.