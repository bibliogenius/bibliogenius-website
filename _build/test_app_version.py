"""Unit tests for the app-version.json builder.

Run: python3 _build/test_app_version.py
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import app_version as av  # noqa: E402


class BuildManifestTests(unittest.TestCase):
    def test_site_version_alone(self):
        self.assertEqual(av.build_manifest('1.5.1'), {'latest': '1.5.1'})

    def test_overrides_are_carried(self):
        manifest = av.build_manifest('1.5.1', {
            'min_supported': '1.3.0',
            'platforms': {'windows': {'latest': '1.5.0'}},
        })
        self.assertEqual(manifest, {
            'latest': '1.5.1',
            'min_supported': '1.3.0',
            'platforms': {'windows': {'latest': '1.5.0'}},
        })

    def test_refuses_what_the_app_would_refuse(self):
        for latest in ('', 'v1.5.1', '1.5.1-beta.1', '1..5'):
            with self.assertRaises(ValueError, msg=latest):
                av.build_manifest(latest)
        with self.assertRaises(ValueError):
            av.build_manifest('1.5.1', {'min_supported': 13})

    def test_refuses_unknown_names(self):
        with self.assertRaises(ValueError):
            av.build_manifest('1.5.1', {'minimum': '1.3.0'})
        with self.assertRaises(ValueError):
            av.build_manifest('1.5.1', {'platforms': {'win': {'latest': '1.5.0'}}})
        with self.assertRaises(ValueError):
            av.build_manifest('1.5.1', {'platforms': {'windows': {'url': 'x'}}})
        with self.assertRaises(ValueError):
            av.build_manifest('1.5.1', {'platforms': {'windows': {}}})

    def test_refuses_a_minimum_above_the_latest(self):
        with self.assertRaises(ValueError):
            av.build_manifest('1.5.1', {'min_supported': '1.6.0'})
        # Numbers, not text: 1.10.0 is above 1.9.0.
        with self.assertRaises(ValueError):
            av.build_manifest('1.9.0', {'min_supported': '1.10.0'})
        with self.assertRaises(ValueError):
            av.build_manifest('1.5.1', {
                'min_supported': '1.5.1',
                'platforms': {'windows': {'latest': '1.5.0'}},
            })


class WriteManifestTests(unittest.TestCase):
    def test_writes_the_file_at_the_site_root(self):
        with tempfile.TemporaryDirectory() as site, \
                tempfile.TemporaryDirectory() as build:
            with open(os.path.join(build, av.OVERRIDES_NAME), 'w') as f:
                json.dump({'min_supported': '1.3.0'}, f)
            out = av.write_manifest(site, build, '1.5.1')
            self.assertEqual(out, os.path.join(site, 'app-version.json'))
            with open(out) as f:
                self.assertEqual(
                    json.load(f), {'latest': '1.5.1', 'min_supported': '1.3.0'})

    def test_no_version_no_file(self):
        with tempfile.TemporaryDirectory() as site, \
                tempfile.TemporaryDirectory() as build:
            self.assertIsNone(av.write_manifest(site, build, ''))
            self.assertEqual(os.listdir(site), [])


if __name__ == '__main__':
    unittest.main()
