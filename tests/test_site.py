import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = []
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v:
                self.links.append(v)
            if k == "id" and v:
                self.ids.append(v)

class SiteTests(unittest.TestCase):
    def test_all_pages(self):
        index = json.loads((DIST / "search-index.json").read_text())
        self.assertGreaterEqual(len(index), 35)
        for row in index:
            p = DIST / row["url"]
            self.assertTrue(p.is_file(), p)
            html = p.read_text()
            self.assertIn("AIPMAndy", html)
            self.assertIn("https://metaver.vip/", html)
            self.assertNotIn("cdn.jsdelivr.net", html)
            parser = LinkParser()
            parser.feed(html)
            self.assertEqual(len(parser.ids), len(set(parser.ids)), p)
            for link in parser.links:
                u = urlsplit(link)
                if u.scheme or u.netloc:
                    continue
                target = (p.parent / unquote(u.path)).resolve() if u.path else p.resolve()
                self.assertTrue(target.is_relative_to(DIST.resolve()), link)
                self.assertTrue(target.is_file(), (str(p), link))
                if u.fragment and target.suffix == ".html":
                    other = LinkParser()
                    other.feed(target.read_text())
                    self.assertIn(unquote(u.fragment), other.ids, (str(p), link))
    def test_100_plays(self):
        text = (ROOT / "docs/25-100-nas-plays.md").read_text()
        nums = [int(x) for x in re.findall(r"^(\d+)\. ", text, re.M)]
        self.assertEqual(nums[:100], list(range(1,101)))

if __name__ == "__main__":
    unittest.main()
