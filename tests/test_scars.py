import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import URLError

SCRIPT = Path(__file__).resolve().parents[1] / 'plugins/graph-relational-scars/skills/graph-relational-scars/scripts/scars.py'
spec = importlib.util.spec_from_file_location('scars', SCRIPT)
scars = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scars)


def record(identifier='SCAR-TEST-01', category='TEST', title='Cache invalidation'):
    row = dict.fromkeys(scars.FIELDS, '')
    row.update(id=identifier, category=category, categorySlug=category.lower(),
               title=title, wound='A stale cached value reached the reader.',
               trap='Assuming lifetime matches cache validity.', reflex='Use the existing disposal hook.')
    return row


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.cache = self.root / 'cache/registry.json'
        self.source = self.root / 'source.json'
        self.source.write_text(json.dumps([record()]))
        scars.refresh(self.cache, self.source)

    def test_invalid_refresh_keeps_last_snapshot(self):
        previous = self.cache.read_bytes()
        invalid_inputs = ['not json', '[]', '{}', json.dumps([record(), record()]),
                          json.dumps([{'id': 'SCAR-TEST-01'}])]
        for invalid in invalid_inputs:
            self.source.write_text(invalid)
            with self.assertRaises(ValueError):
                scars.refresh(self.cache, self.source)
            self.assertEqual(self.cache.read_bytes(), previous)

    def test_failed_download_preserves_cache(self):
        previous = self.cache.read_bytes()
        with patch.object(scars, 'download', side_effect=URLError('offline')):
            with self.assertRaises(URLError):
                scars.refresh(self.cache)
        self.assertEqual(self.cache.read_bytes(), previous)

    def test_failed_atomic_replace_preserves_cache_and_cleans_temporary(self):
        previous = self.cache.read_bytes()
        with patch.object(scars.os, 'replace', side_effect=OSError('write failed')):
            with self.assertRaises(OSError):
                scars.refresh(self.cache, self.source)
        self.assertEqual(self.cache.read_bytes(), previous)
        self.assertEqual(list(self.cache.parent.glob('.registry-*')), [])

    def test_oversize_input_is_rejected(self):
        with self.assertRaises(ValueError):
            scars.read_bounded(io.BytesIO(b'123456'), 5)

    def test_redirect_cannot_change_host_or_scheme(self):
        for target in ['http://syntheticscars.org/registry.json', 'https://example.com/registry.json']:
            with self.assertRaises(ValueError):
                scars.FixedURLRedirect().redirect_request(None, None, 302, '', {}, target)

    def test_search_uses_scope_limit_and_real_matches(self):
        rows = [record(f'SCAR-TEST-{i:02d}') for i in range(1, 10)]
        rows.append(record('SCAR-STATE-01', 'STATE', 'Cache lifetime'))
        matches = scars.search(rows, 'cache invalidation', 'TEST', 3)
        self.assertEqual(len(matches), 3)
        self.assertTrue(all(row['category'] == 'TEST' for row in matches))
        self.assertEqual(len(scars.search(rows, 'cache', 'state')), 1)
        self.assertEqual(scars.search(rows, 'xyznonexistenttoken'), [])
        with self.assertRaises(ValueError):
            scars.search(rows, 'the and of')

    def test_registry_text_is_only_data_and_output_is_bounded(self):
        sentinel = self.root / 'should-not-exist'
        row = record()
        row['reflex'] = f"__import__('pathlib').Path({str(sentinel)!r}).touch()" + '\x1b' + 'x' * 2000
        self.source.write_text(json.dumps([row]))
        scars.refresh(self.cache, self.source)
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            code = scars.main(['--cache', str(self.cache), 'show', row['id'], '--max-chars', '200'])
        output = json.loads(stdout.getvalue())
        self.assertEqual(code, 0)
        self.assertEqual(output['source_kind'], 'untrusted_upstream_claim')
        self.assertIn('reflex', output['truncated_fields'])
        self.assertLessEqual(len(output['record']['reflex']), 200)
        self.assertFalse(sentinel.exists())
        self.assertNotIn('\x1b', stdout.getvalue())

    def test_missing_id_has_explicit_error_without_fabrication(self):
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            code = scars.main(['--cache', str(self.cache), 'show', 'SCAR-UNKNOWN-99'])
        self.assertEqual(code, 1)
        self.assertIn('Unknown scar ID', json.loads(stderr.getvalue())['error'])

    def test_local_search_never_downloads(self):
        with patch.object(scars, 'download', side_effect=AssertionError('network used')):
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                code = scars.main(['--cache', str(self.cache), 'search', 'cache'])
        self.assertEqual(code, 0)
        self.assertEqual(len(json.loads(stdout.getvalue())['matches']), 1)


if __name__ == '__main__':
    unittest.main(verbosity=2)
