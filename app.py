#!/usr/bin/env python3
"""A file-based Markdown blog.

Project #37 - Manzi's 100 GitHub Projects Roadmap
"""
from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, tostring

import markdown
from flask import Flask, abort, render_template, request, Response

BLOG_DIR = Path(os.environ.get("BLOG_DIR", Path(__file__).parent / "posts"))
SITE_TITLE = os.environ.get("SITE_TITLE", "Manzi builds")
SITE_URL = os.environ.get("SITE_URL", "http://localhost:5000")

app = Flask(__name__)


def parse_front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text

    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text

    meta: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip().lower()] = value.strip()
    return meta, parts[2].lstrip("\n")


def load_post(path: Path) -> dict:
    meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
    date = meta.get("date", "1970-01-01")
    try:
        published = datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        published = datetime(1970, 1, 1)

    words = len(body.split())
    return {
        "slug": path.stem,
        "title": meta.get("title", path.stem.replace("-", " ").title()),
        "date": date,
        "published": published,
        "tags": [tag.strip().lower() for tag in meta.get("tags", "").split(",") if tag.strip()],
        "summary": meta.get("summary", ""),
        "body": body,
        "html": markdown.markdown(body, extensions=["fenced_code", "tables"]),
        "reading_minutes": max(1, round(words / 200)),
    }


def all_posts() -> list[dict]:
    if not BLOG_DIR.exists():
        return []
    posts = [load_post(path) for path in BLOG_DIR.glob("*.md")]
    return sorted(posts, key=lambda post: post["published"], reverse=True)


@app.get("/")
def index():
    return render_template("index.html", posts=all_posts(), title=SITE_TITLE)


@app.get("/post/<slug>")
def post(slug: str):
    match = next((item for item in all_posts() if item["slug"] == slug), None)
    if match is None:
        abort(404)
    return render_template("post.html", post=match, title=match["title"])


@app.get("/tag/<tag>")
def tag(tag: str):
    tag = tag.lower()
    posts = [post for post in all_posts() if tag in post["tags"]]
    return render_template("index.html", posts=posts, title=f"#{tag}", active_tag=tag)


@app.get("/feed.xml")
def feed():
    rss = Element("rss", version="2.0")
    channel = SubElement(rss, "channel")
    SubElement(channel, "title").text = SITE_TITLE
    SubElement(channel, "link").text = SITE_URL
    SubElement(channel, "description").text = "Notes from building 100 projects."

    for item in all_posts()[:20]:
        entry = SubElement(channel, "item")
        SubElement(entry, "title").text = item["title"]
        SubElement(entry, "link").text = f"{SITE_URL}/post/{item['slug']}"
        SubElement(entry, "guid").text = f"{SITE_URL}/post/{item['slug']}"
        SubElement(entry, "pubDate").text = item["published"].strftime("%a, %d %b %Y 00:00:00 +0000")
        SubElement(entry, "description").text = item["summary"] or item["html"][:300]

    xml = b'<?xml version="1.0" encoding="UTF-8"?>\n' + tostring(rss, encoding="utf-8")
    return Response(xml, mimetype="application/rss+xml")


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html", title="Not found"), 404


if __name__ == "__main__":
    app.run(debug=True)