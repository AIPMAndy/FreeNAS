import json
import re
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit, quote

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
        canonicals = set()
        for row in index:
            p = DIST / row["url"]
            self.assertTrue(p.is_file(), p)
            html = p.read_text()
            self.assertIn("AIPMAndy", html)
            self.assertIn("https://metaver.vip/", html)
            self.assertNotIn("cdn.jsdelivr.net", html)
            self.assertIn("https://www.a6no1.cn/", html)
            self.assertIn("https://metaver.vip/services", html)
            self.assertEqual(html.count('data-copy="AIPMAndy"'), 2)
            self.assertIn("<code>微信 AIPMAndy</code>", html)
            canonical = re.search(r'<link rel="canonical" href="([^"]+)">', html).group(1)
            expected = "https://aipmandy.github.io/FreeNAS/" + ("" if row["url"] == "index.html" else quote(row["url"], safe="/"))
            self.assertEqual(canonical, expected)
            canonicals.add(canonical)
            schema = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S).group(1))
            self.assertEqual(schema["url"], canonical)
            language = "en" if row["url"] == "README.en.html" else "zh-CN"
            self.assertEqual(schema["inLanguage"], language)
            self.assertIn('<html lang="zh-CN"', html)  # shared navigation remains Chinese
            if language == "en":
                self.assertIn('<article class="doc-article" lang="en">', html)
            else:
                self.assertNotIn('<article class="doc-article" lang="en">', html)
            self.assertEqual(schema["author"]["name"], "AI 酋长 Andy")
            self.assertTrue(schema["isBasedOn"].startswith("https://github.com/AIPMAndy/FreeNAS/blob/main/"))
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
        sitemap = ET.parse(DIST / "sitemap.xml")
        locs = [node.text for node in sitemap.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
        self.assertEqual(len(locs), len(set(locs)))
        self.assertEqual(set(locs), canonicals)
        self.assertIn("Sitemap: https://aipmandy.github.io/FreeNAS/sitemap.xml", (DIST / "robots.txt").read_text())

    def test_100_plays(self):
        text = (ROOT / "docs/25-100-nas-plays.md").read_text()
        nums = [int(x) for x in re.findall(r"^(\d+)\. ", text, re.M)]
        self.assertEqual(nums[:100], list(range(1,101)))

if __name__ == "__main__":
    unittest.main()
