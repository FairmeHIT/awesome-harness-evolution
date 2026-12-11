"""Release checks must catch broken navigation without network access."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def checker():
    spec = importlib.util.spec_from_file_location('release_check', ROOT / 'scripts/check_release.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ReleaseTests(unittest.TestCase):
    def test_link_and_anchor_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'README.md').write_text('# Home\n[ok](page.md#target)\n', encoding='utf-8')
            (root / 'page.md').write_text('<a id="target"></a>\n', encoding='utf-8')
            self.assertEqual(checker().check_markdown(root), [])
            (root / 'page.md').write_text('# Other\n', encoding='utf-8')
            self.assertTrue(checker().check_markdown(root))

    def test_missing_escape_and_private_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'README.md').write_text('[missing](gone.md)\n[out](../outside.md)\nC:\\Users\\private\\file.txt\n', encoding='utf-8')
            self.assertGreaterEqual(len(checker().check_markdown(root)), 3)

    def test_checked_in_public_pages(self):
        self.assertEqual(checker().check_markdown(ROOT), [])
