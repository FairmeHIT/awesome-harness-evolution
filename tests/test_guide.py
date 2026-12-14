"""Regression checks for the offline edition and its catalog boundary."""
import importlib.util
import json
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('guide', ROOT / 'scripts/guide.py')
guide = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guide)


class GuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = json.loads((ROOT / 'data/entries.json').read_text(encoding='utf-8'))
        cls.site, cls.ids = guide.render(ROOT, cls.entries)
        page = cls.site['guide/index.html']
        cls.rows = json.loads(re.search(r'<script id="dataset"[^>]*>(.*?)</script>', page, re.S)[1])

    def test_localized_readme_previews(self):
        en = (ROOT / 'README.md').read_text(encoding='utf-8')
        zh = (ROOT / 'README.zh-CN.md').read_text(encoding='utf-8')
        self.assertIn('](docs/guide-preview.en.svg)](docs/en/algorithms.md)', en)
        self.assertNotIn('docs/guide-preview.png', en)
        self.assertIn('](docs/guide-preview.png)](docs/zh-CN/algorithms.md)', zh)
        svg = ElementTree.parse(ROOT / 'docs/guide-preview.en.svg')
        self.assertNotRegex(''.join(svg.getroot().itertext()), r'[\u3400-\u9fff]')

    def test_catalog_and_supplements(self):
        urls = {e['id']: e['url'] for e in self.entries}
        self.assertEqual(urls, {r['id']: r['url'] for r in self.rows if not r['extra']})
        for row in self.rows:
            if row['extra']:
                self.assertTrue(row['kit'].startswith('https://'))
            if row['group'] < 7:
                for key in ('input', 'edit', 'pick', 'risk', 'example', 'result'):
                    self.assertTrue(row[key], (row['id'], key))

    def test_indexes_and_reports(self):
        for key in self.ids:
            path = f'guide/algorithms/{key}.html'
            for lang in ('en', 'zh-CN'):
                self.assertIn(path, self.site[f'docs/{lang}/algorithms.md'])
            self.assertIn(f'?method={key}#compare', self.site[path])
            for anchor in ('architecture', 'key-formulas', 'key-conclusions', 'sources'):
                self.assertIn(f'id="{anchor}"', self.site[path])
        for text in self.site.values():
            self.assertNotRegex(text, r'file://|research-protocol\.md|rsi-real-pilot|Native Eval|\.{2}/references/|@@[A-Z]+@@')

    def test_broken_article_link_fails(self):
        for link in ('../private.md', '#missing', 'file:///local'):
            with self.assertRaises(ValueError):
                guide.validate_site({'guide/index.html': f'<a href="{link}">x</a>'})

    def test_guide_uses_stable_ids(self):
        self.assertEqual(guide.render(ROOT, list(reversed(self.entries)))[0], self.site)
