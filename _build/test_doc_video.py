"""Unit tests for the tutorial videos embedded in documentation guides.

Run: python3 _build/test_doc_video.py
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import doc_video as dv  # noqa: E402

CATALOGUE = {
    'bulk-shelving': {
        'recorded': '2026-12-07',
        'app_version': '1.5.1',
        'duration': 107,
        'width': 640,
        'height': 1078,
        'dubbed': ['en'],
        'subtitled': ['de'],
        'title': {'fr': 'Ranger <vite>', 'en': 'Shelve quickly',
                  'de': 'Schnell einräumen'},
    },
}
UI_FR = {
    'lang_name': 'Français',
    'video_caption': 'Extrait du webinaire du {date}, version {version}.',
    'video_dubbed': '',
    'video_transcript': 'Transcription',
}
UI_EN = {
    'lang_name': 'English',
    'video_caption': 'From the {date} webinar, version {version}.',
    'video_dubbed': 'Synthetic voice.',
    'video_transcript': 'Transcript',
}
UI_DE = {
    'lang_name': 'Deutsch',
    'video_caption': 'Aus dem Webinar vom {date}, Version {version}.',
    'video_dubbed': 'Synthetische Stimme.',
    'video_subtitled': 'Originalton auf Französisch.',
    'video_transcript': 'Transkript',
}
VTT = 'WEBVTT\n\n00:00:00.000 --> 00:00:02.000\nBonjour à\ntous.\n\n00:00:02.000 --> 00:00:04.000\nOn range.\n'


class FormatDateTests(unittest.TestCase):
    def test_each_language(self):
        self.assertEqual(dv.format_date('2026-12-07', 'fr'), '7 décembre 2026')
        self.assertEqual(dv.format_date('2026-12-07', 'en'), 'December 7, 2026')
        self.assertEqual(dv.format_date('2026-12-07', 'es'), '7 de diciembre de 2026')
        self.assertEqual(dv.format_date('2026-12-07', 'de'), '7. Dezember 2026')

    def test_french_first_of_month(self):
        self.assertEqual(dv.format_date('2026-12-01', 'fr'), '1er décembre 2026')


class VttToTextTests(unittest.TestCase):
    def test_joins_cue_lines_and_drops_timings(self):
        self.assertEqual(dv.vtt_to_text(VTT), 'Bonjour à tous. On range.')


class CaptionTests(unittest.TestCase):
    def test_date_and_version(self):
        self.assertEqual(
            dv.caption_text(CATALOGUE['bulk-shelving'], 'fr', UI_FR),
            'Extrait du webinaire du 7 décembre 2026, version 1.5.1.',
        )

    def test_dubbed_language_says_so(self):
        self.assertTrue(
            dv.caption_text(CATALOGUE['bulk-shelving'], 'en', UI_EN)
            .endswith('Synthetic voice.')
        )


class EmbedTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.media = os.path.join(self.tmp.name, 'media', 'tutorials')
        os.makedirs(self.media)
        self._write('bulk-shelving.fr.vtt', VTT)

    def tearDown(self):
        self.tmp.cleanup()

    def _write(self, name, content=''):
        with open(os.path.join(self.media, name), 'w', encoding='utf-8') as f:
            f.write(content)

    def _embed(self, html, lang='fr', ui=UI_FR):
        return dv.embed_videos(
            html, CATALOGUE, lang, ui, '../', self.tmp.name,
            'https://example.org', 'https://example.org/docs/x.html',
        )

    def test_directive_becomes_a_native_player(self):
        html, nodes, _ = self._embed('<p>Intro</p>\n<p>{{video:bulk-shelving}}</p>')
        self.assertIn('<p>Intro</p>', html)
        self.assertNotIn('{{video', html)
        self.assertIn('<video controls preload="none" playsinline', html)
        self.assertIn('src="../media/tutorials/bulk-shelving.fr.mp4"', html)
        self.assertIn('poster="../media/tutorials/bulk-shelving.jpg"', html)
        self.assertIn(
            '<track kind="captions" src="../media/tutorials/bulk-shelving.fr.vtt"'
            ' srclang="fr" label="Français">', html)
        self.assertIn('7 décembre 2026, version 1.5.1', html)
        self.assertIn('<p>Bonjour à tous. On range.</p>', html)
        self.assertEqual(len(nodes), 1)

    def test_title_is_escaped(self):
        html, _, _ = self._embed('<p>{{video:bulk-shelving}}</p>')
        self.assertIn('Ranger &lt;vite&gt;', html)
        self.assertNotIn('<vite>', html)

    def test_schema_node(self):
        _, nodes, _ = self._embed('<p>{{video:bulk-shelving}}</p>')
        node = nodes[0]
        self.assertEqual(node['@type'], 'VideoObject')
        self.assertEqual(node['duration'], 'PT107S')
        self.assertEqual(
            node['contentUrl'],
            'https://example.org/media/tutorials/bulk-shelving.fr.mp4')
        self.assertEqual(node['transcript'], 'Bonjour à tous. On range.')

    def test_schema_description_says_what_the_video_shows(self):
        entry = dict(CATALOGUE['bulk-shelving'],
                     description={'fr': 'Ranger cinquante livres.'})
        self.assertEqual(
            dv.description_text(entry, 'fr', UI_FR),
            'Ranger cinquante livres. '
            + dv.caption_text(entry, 'fr', UI_FR))

    def test_schema_description_falls_back_to_the_caption(self):
        entry = CATALOGUE['bulk-shelving']
        self.assertEqual(
            dv.description_text(entry, 'fr', UI_FR),
            dv.caption_text(entry, 'fr', UI_FR))

    def test_missing_video_file_is_a_warning(self):
        _, _, warnings = self._embed('<p>{{video:bulk-shelving}}</p>')
        self.assertIn('missing media/tutorials/bulk-shelving.fr.mp4', warnings)
        self._write('bulk-shelving.fr.mp4')
        self._write('bulk-shelving.jpg')
        _, _, warnings = self._embed('<p>{{video:bulk-shelving}}</p>')
        self.assertEqual(warnings, [])

    def test_subtitled_language_plays_the_original_soundtrack(self):
        self._write('bulk-shelving.de.vtt', VTT)
        html, nodes, _ = dv.embed_videos(
            '<p>{{video:bulk-shelving}}</p>', CATALOGUE, 'de', UI_DE, '../../',
            self.tmp.name, 'https://example.org', 'https://example.org/de/x.html',
        )
        self.assertIn('src="../../media/tutorials/bulk-shelving.fr.mp4"', html)
        self.assertIn(
            '<track kind="captions" src="../../media/tutorials/bulk-shelving.de.vtt"'
            ' srclang="de" label="Deutsch" default>', html)
        self.assertIn('Originalton auf Französisch.', html)
        self.assertNotIn('Synthetische Stimme.', html)
        self.assertTrue(nodes[0]['contentUrl'].endswith('bulk-shelving.fr.mp4'))
        self.assertEqual(nodes[0]['inLanguage'], 'fr')

    def test_unknown_video_fails(self):
        with self.assertRaises(dv.VideoError):
            self._embed('<p>{{video:nope}}</p>')

    def test_language_without_a_version_fails(self):
        with self.assertRaises(dv.VideoError):
            self._embed('<p>{{video:bulk-shelving}}</p>', lang='es', ui=UI_EN)

    def test_missing_captions_fail(self):
        with self.assertRaises(dv.VideoError):
            self._embed('<p>{{video:bulk-shelving}}</p>', lang='en', ui=UI_EN)

    def test_page_without_directive_is_untouched(self):
        html, nodes, warnings = self._embed('<p>Plain</p>')
        self.assertEqual((html, nodes, warnings), ('<p>Plain</p>', [], []))


if __name__ == '__main__':
    unittest.main()
