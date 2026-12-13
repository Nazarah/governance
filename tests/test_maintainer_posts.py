import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from maintainer_posts import load_posts, post_index


class MaintainerPostsTests(unittest.TestCase):
    def test_loading_order_metadata_and_escaping(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            (folder / 'README.md').write_text('not a post')
            for filename, title, day in [('first.md', 'First & foremost', '2026-01-01'), ('newer.md', 'Newer', '2026-02-01')]:
                (folder / filename).write_text(f'---\ntitle: "{title}"\nauthor: A Maintainer\ndate: {day}\ndescription: A summary\n---\n\nBody.\n')
            posts = load_posts(folder)
            self.assertEqual([p['slug'] for p in posts], ['newer', 'first'])
            self.assertIn('First &amp; foremost', post_index(posts))
            (folder / 'invalid.md').write_text('---\ntitle: Missing fields\n---\n\nBody')
            with self.assertRaisesRegex(ValueError, 'author'):
                load_posts(folder)

    def test_markdown_post_is_published_as_html(self):
        fixture = ROOT / 'from-maintainers' / 'test-fixture-post.md'
        self.assertFalse(fixture.exists())
        try:
            fixture.write_text('---\ntitle: Fixture design story\nauthor: Example Maintainer\ndate: 2026-01-02\ndescription: A test summary\n---\n\n## The problem\n\nRead the [proposal](../proposals/ODEP-0001.md).\n')
            subprocess.run([sys.executable, 'scripts/generate_site.py'], cwd=ROOT, check=True, capture_output=True)
            index = (ROOT / '_site/from-maintainers/index.html').read_text()
            page = (ROOT / '_site/from-maintainers/test-fixture-post/index.html').read_text()
            sitemap = (ROOT / '_site/sitemap.xml').read_text()
            self.assertIn('/governance/from-maintainers/test-fixture-post/', index)
            self.assertIn('Example Maintainer', page)
            self.assertIn('id="the-problem"', page)
            self.assertIn('/governance/proposals/ODEP-0001/', page)
            self.assertIn('/governance/from-maintainers/test-fixture-post/', sitemap)
            self.assertEqual(page.count('<h1'), 1)
        finally:
            fixture.unlink(missing_ok=True)


if __name__ == '__main__':
    unittest.main()
