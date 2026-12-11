"""Offline contract tests. Run: python -m unittest discover -s tests -v."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import re
from datetime import date
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts' / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validator = load_script('validate')
        cls.entries = json.loads((ROOT / 'data/entries.json').read_text(encoding='utf-8'))
        cls.taxonomy = json.loads((ROOT / 'data/taxonomy.json').read_text(encoding='utf-8'))

    def test_seed_catalog_valid(self):
        self.assertEqual(self.validator.validate(self.entries, self.taxonomy), [])

    def test_invalid_entry_fixtures(self):
        fixtures = json.loads((ROOT / 'tests/fixtures/invalid_entries.json').read_text(encoding='utf-8'))
        for fixture in fixtures:
            with self.subTest(fixture=fixture['name']):
                entries = copy.deepcopy(self.entries)
                entries[0].update(fixture['patch'])
                self.assertTrue(self.validator.validate(entries, self.taxonomy))

    def test_missing_required_fields(self):
        for field in ('id', 'name', 'type', 'stage', 'url', 'summary', 'tags',
                      'mode', 'status', 'added', 'verification'):
            with self.subTest(field=field):
                entries = copy.deepcopy(self.entries)
                del entries[0][field]
                self.assertTrue(self.validator.validate(entries, self.taxonomy))

    def test_duplicate_ids_and_urls(self):
        entries = copy.deepcopy(self.entries)
        entries.append(copy.deepcopy(entries[0]))
        self.assertTrue(self.validator.validate(entries, self.taxonomy))
        entries[-1]['id'] = 'distinct-id'
        entries[-1]['url'] = 'https://arxiv.org/pdf/2310.03714v2.pdf'
        self.assertTrue(self.validator.validate(entries, self.taxonomy))

    def test_url_normalization(self):
        normalize = self.validator.normalize_url
        self.assertEqual(normalize('https://arxiv.org/pdf/2310.03714v2.pdf'),
                         normalize('https://arxiv.org/abs/2310.03714'))
        self.assertEqual(normalize('https://github.com/Example/Project/'),
                         normalize('https://github.com/example/project'))
        self.assertEqual(normalize('https://github.com/Example/Project.git'),
                         normalize('https://github.com/example/project'))
        self.assertEqual(normalize('https://arxiv.org/abs/2310.03714?utm_source=catalog'),
                         normalize('https://arxiv.org/abs/2310.03714'))

    def test_public_url_policy(self):
        for url in ('https://arxiv.org/abs/2310.03714', 'https://github.com/org/repo',
                    'https://[2606:4700:4700::1111]/'):
            with self.subTest(url=url):
                self.assertTrue(self.validator.is_public_url(url))
        for url in ('file:///tmp/a', 'D:\\private\\a.md', '../report.md',
                    'https://user:secret@example.com/a', 'http://localhost/a',
                    'https://127.0.0.1/a', 'https://[::1]/a', 'https://10.0.0.1/a',
                    'https://169.254.169.254/', 'https://192.0.2.1/',
                    'https://intranet/a', 'https://a.local/a', 'https://a.internal/a',
                    'https://a.localhost/a', 'https://example.com:invalid/a',
                    'https://example.com\\@localhost/a', 'https://example.com/a b'):
            with self.subTest(url=url):
                self.assertFalse(self.validator.is_public_url(url))

    def test_invalid_taxonomy(self):
        for mutate in ('duplicate', 'missing_translation', 'invalid_slug'):
            taxonomy = copy.deepcopy(self.taxonomy)
            if mutate == 'duplicate':
                taxonomy['stages'].append(copy.deepcopy(taxonomy['stages'][0]))
            elif mutate == 'missing_translation':
                del taxonomy['stages'][0]['name']['zh-CN']
            else:
                taxonomy['stages'][0]['id'] = '../escape'
            with self.subTest(mutate=mutate):
                self.assertTrue(self.validator.validate(self.entries, taxonomy))

    def test_optional_fields(self):
        entries = copy.deepcopy(self.entries)
        for entry in entries:
            entry.pop('featured', None)
        entries[0].update(year=date.today().year + 1, featured=1, order=0,
                          links={'code': 'https://github.com/example/project',
                                 'docs': 'https://example.com/docs'},
                          blurb={'en': 'Short introduction.', 'zh-CN': '简短介绍。'},
                          comparison={'target': {'en': 'Prompts', 'zh-CN': '提示词'}},
                          comparison_source='Methods, section 2')
        entries[0]['verification']['note'] = 'Identity and mechanism checked.'
        self.assertEqual(self.validator.validate(entries, self.taxonomy), [])
        for patch in ({'year': True}, {'year': 1999}, {'year': date.today().year + 2},
                      {'featured': 0}, {'featured': 9}, {'featured': True},
                      {'order': -1}, {'order': 1000}, {'order': 1.5},
                      {'links': {'code': 'http://localhost/a'}},
                      {'links': {'other': 'https://example.com/a'}}, {'links': []},
                      {'blurb': {'en': 'Missing translation'}},
                      {'comparison': {'target': 'not bilingual'}},
                      {'comparison': {'unknown': {'en': 'a', 'zh-CN': '甲'}}},
                      {'comparison_source': ''},
                      {'verification': dict(entries[0]['verification'], note=123)}):
            with self.subTest(patch=patch):
                invalid = copy.deepcopy(entries)
                invalid[0].update(patch)
                self.assertTrue(self.validator.validate(invalid, self.taxonomy))
        duplicate = copy.deepcopy(entries[0])
        duplicate.update(id='another-featured', url='https://example.com/unique')
        self.assertTrue(self.validator.validate(entries + [duplicate], self.taxonomy))


class MarkdownURLTests(unittest.TestCase):
    def test_parentheses_are_encoded_in_rendered_destinations(self):
        builder = load_script('build')
        entry = {'name': 'Example', 'url': 'https://example.org/paper_(draft)',
                 'links': {'code': 'https://example.org/code)'}}
        self.assertIn('paper_%28draft%29', builder.resource_link(entry))
        self.assertIn('code%29', builder.extra_links(entry, 'en'))


class BuilderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.builder = load_script('build')
        cls.entries = json.loads((ROOT / 'data/entries.json').read_text(encoding='utf-8'))
        cls.taxonomy = json.loads((ROOT / 'data/taxonomy.json').read_text(encoding='utf-8'))

    def test_deterministic_and_input_order_independent(self):
        first = self.builder.render(self.entries, self.taxonomy)
        self.assertEqual(first, self.builder.render(self.entries, self.taxonomy))
        self.assertEqual(first, self.builder.render(list(reversed(self.entries)), self.taxonomy))
        self.assertEqual(set(first), {'README.md', 'README.zh-CN.md',
                                     'docs/en/comparison.md', 'docs/zh-CN/comparison.md'} | {
            'docs/' + lang + '/' + stage['id'] + '.md'
            for lang in ('en', 'zh-CN') for stage in self.taxonomy['stages']})
        for path, content in first.items():
            with self.subTest(path=path):
                self.assertTrue(content.endswith('\n'))
                self.assertNotIn('\r', content)

    def test_reader_first_previews_and_comparison(self):
        entries = []
        for index in range(9):
            entry = copy.deepcopy(self.entries[0])
            entry.pop('featured', None)
            entry.pop('comparison', None)
            entry.update(id=f'resource-{index}', name=f'Resource {index}',
                         url=f'https://example.com/resource-{index}', order=index,
                         year=2024, blurb={'en': 'Compact blurb.', 'zh-CN': '简短介绍。'},
                         links={'code': f'https://github.com/example/repo-{index}'})
            if index < 8:
                entry['featured'] = 8 - index
            entries.append(entry)
        entries[0]['comparison'] = {'target': {'en': 'Prompt template', 'zh-CN': '提示词模板'}}
        entries[0]['comparison_source'] = 'Section 2'
        outputs = self.builder.render(entries, self.taxonomy)
        for lang, home in (('en', 'README.md'), ('zh-CN', 'README.zh-CN.md')):
            text = outputs[home]
            featured = text.split('<!-- featured:start -->')[1].split('<!-- featured:end -->')[0]
            self.assertLess(featured.index('Resource 7'), featured.index('Resource 0'))
            preview = text.split('<!-- browse:start -->')[1].split('<!-- browse:end -->')[0]
            self.assertEqual(len(re.findall(r'^- ', preview, re.M)), 9)
            self.assertIn('Resource 8', preview)
            self.assertIn('<details>', preview)
            self.assertNotIn('Sources and verification', text)
            self.assertNotIn(entries[0]['verification']['locator'], text)
            self.assertIn('2024', text)
            self.assertIn('Compact blurb.' if lang == 'en' else '简短介绍。', text)
            page = outputs[f'docs/{lang}/{entries[0]["stage"]}.md']
            self.assertIn('<details>', page)
            self.assertIn(entries[0]['verification']['source_url'], page)
            comparison = outputs[f'docs/{lang}/comparison.md']
            self.assertIn('Prompt template' if lang == 'en' else '提示词模板', comparison)
            self.assertIn(entries[0]['url'], comparison)
            self.assertNotIn('Resource 1', comparison)
            self.assertIn('| — | — | — |', comparison)
        self.assertEqual(outputs, self.builder.render(list(reversed(entries)), self.taxonomy))

    def test_release_surface_is_reader_complete(self):
        outputs = self.builder.render(self.entries, self.taxonomy)
        for home in ('README.md', 'README.zh-CN.md'):
            for entry in self.entries:
                self.assertIn(entry['url'], outputs[home])
            self.assertIn('Observe', outputs[home])
            self.assertIn('📄', outputs[home])

    def test_legacy_fallback_and_empty_stage_navigation(self):
        entries = copy.deepcopy(self.entries[:1])
        for key in ('featured', 'blurb', 'year', 'links', 'comparison'):
            entries[0].pop(key, None)
        outputs = self.builder.render(entries, self.taxonomy)
        home = outputs['README.md']
        self.assertIn(self.builder.escape(entries[0]['summary']['en']), home)
        featured = home.split('<!-- featured:start -->')[1].split('<!-- featured:end -->')[0]
        self.assertIn(entries[0]['url'], featured)
        for stage in self.taxonomy['stages']:
            path = f'docs/en/{stage["id"]}.md'
            self.assertIn(path, outputs)
            if stage['id'] != entries[0]['stage']:
                self.assertNotIn('](' + path + ')', home)
        self.assertIn('contribution gap', home)


    def test_local_navigation_targets(self):
        outputs = self.builder.render(self.entries, self.taxonomy)
        static = {'LICENSE', 'CONTRIBUTING.md', 'CONTRIBUTING.zh-CN.md',
                  'docs/en/curation.md', 'docs/zh-CN/curation.md'}
        from posixpath import normpath, dirname, join
        for name, content in outputs.items():
            for target in re.findall(r'\]\(([^)]+)\)', content):
                if urlsplit(target).scheme or target.startswith('#'):
                    continue
                resolved = normpath(join(dirname(name), target.split('#')[0]))
                self.assertTrue(resolved in outputs or resolved in static or
                                (ROOT / resolved).is_file(), (name, target))

    def test_invalid_data_cli_is_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'data').mkdir()
            (root / 'data/entries.json').write_text('[null]', encoding='utf-8')
            (root / 'data/taxonomy.json').write_text(json.dumps(self.taxonomy), encoding='utf-8')
            for script in ('validate', 'build'):
                result = subprocess.run([sys.executable, str(ROOT / f'scripts/{script}.py'),
                                         '--root', str(root)], capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn('Traceback', result.stderr)

    def test_build_check_drift_and_stale_pages(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'data').mkdir()
            for name in ('entries.json', 'taxonomy.json'):
                (root / 'data' / name).write_bytes((ROOT / 'data' / name).read_bytes())
            command = [sys.executable, str(ROOT / 'scripts/build.py'), '--root', str(root)]
            def run(*args):
                return subprocess.run(command + list(args), capture_output=True, text=True)
            self.assertNotEqual(run('--check').returncode, 0)
            result = run()
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            snapshot = {p.relative_to(root): p.read_bytes() for p in root.rglob('*.md')}
            self.assertEqual(run('--check').returncode, 0)
            self.assertEqual(run().returncode, 0)
            self.assertEqual(snapshot, {p.relative_to(root): p.read_bytes() for p in root.rglob('*.md')})
            (root / 'README.md').write_text('drift\n', encoding='utf-8')
            self.assertNotEqual(run('--check').returncode, 0)
            self.assertEqual(run().returncode, 0)
            stale = root / 'docs/en/retired-stage.md'
            stale.write_text('<!-- Generated by scripts/build.py; do not edit. -->\nold\n', encoding='utf-8')
            handwritten = root / 'docs/en/editor-notes.md'
            handwritten.write_text('Not managed.\n', encoding='utf-8')
            self.assertNotEqual(run('--check').returncode, 0)
            self.assertEqual(run().returncode, 0)
            self.assertFalse(stale.exists())
            self.assertTrue(handwritten.exists())
            self.assertEqual(run('--check').returncode, 0)


if __name__ == '__main__':
    unittest.main()
