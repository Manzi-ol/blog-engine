import os
import tempfile
import unittest
from pathlib import Path

_tmp = tempfile.TemporaryDirectory()
_posts = Path(_tmp.name) / "posts"
_posts.mkdir()
(_posts / "hello.md").write_text(
    "---\ntitle: Hello\ndate: 2026-12-01\ntags: python, flask\nsummary: A summary\n---\n\n# Hi\n\nBody text.",
    encoding="utf-8",
)
(_posts / "second.md").write_text(
    "---\ntitle: Second\ndate: 2026-12-03\ntags: react\n---\n\nAnother post.",
    encoding="utf-8",
)
os.environ["BLOG_DIR"] = str(_posts)

from app import app  # noqa: E402


class BlogTests(unittest.TestCase):
    def setUp(self):
        app.testing = True
        self.client = app.test_client()

    def test_index_lists_posts_newest_first(self):
        response = self.client.get("/")
        body = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertLess(body.index("Second"), body.index("Hello"))

    def test_post_page_renders_markdown(self):
        response = self.client.get("/post/hello")
        body = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn("<h1>Hi</h1>", body)
        self.assertIn("Body text.", body)

    def test_tag_page_filters(self):
        body = self.client.get("/tag/react").get_data(as_text=True)
        self.assertIn("Second", body)
        self.assertNotIn("Hello", body)

    def test_missing_post_404(self):
        self.assertEqual(self.client.get("/post/nope").status_code, 404)

    def test_feed_is_xml(self):
        response = self.client.get("/feed.xml")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"<rss", response.data)
        self.assertIn(b"Second", response.data)


if __name__ == "__main__":
    unittest.main()