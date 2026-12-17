"""Unit tests for the use-case pages ("situation" pages).

Run: python3 _build/test_usecase.py
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import usecase as uc  # noqa: E402

BODY = """# Lend your books

BiblioGenius keeps the list of your loans.

## Who is it for? {#for-whom}

Readers who lend.

## How do you do it? {#steps}

1. **Add your books.** Scan them. → [Scanning](/docs/add-book.html#scan)
2. **Lend a book.** Tap **"Lend"**, then confirm.

## What do you gain? {#benefits}

- You always know who has your books.

## What can the app not do yet? {#limits}

- No web version.

## Frequently asked questions {#faq}

### Is it free?

Yes. No ads.

It is open source.

### Do I need an account?

No.
"""


class SplitSectionsTests(unittest.TestCase):
    def test_title_lead_and_sections(self):
        page = uc.split_sections(BODY)
        self.assertEqual(page.title, 'Lend your books')
        self.assertEqual(page.lead, 'BiblioGenius keeps the list of your loans.')
        self.assertEqual(
            [s.id for s in page.sections],
            ['for-whom', 'steps', 'benefits', 'limits', 'faq'],
        )
        self.assertEqual(page.section('limits').heading, 'What can the app not do yet?')
        self.assertIn('No web version.', page.section('limits').markdown)

    def test_missing_required_section_is_an_error(self):
        body = BODY.replace('## What can the app not do yet? {#limits}\n\n- No web version.\n', '')
        with self.assertRaisesRegex(uc.UsecaseError, 'limits'):
            uc.split_sections(body)

    def test_heading_without_id_is_an_error(self):
        body = BODY.replace('{#benefits}', '')
        with self.assertRaisesRegex(uc.UsecaseError, 'What do you gain'):
            uc.split_sections(body)

    def test_unknown_section_id_is_an_error(self):
        body = BODY.replace('{#benefits}', '{#gains}')
        with self.assertRaisesRegex(uc.UsecaseError, 'gains'):
            uc.split_sections(body)

    def test_missing_title_is_an_error(self):
        with self.assertRaisesRegex(uc.UsecaseError, 'title'):
            uc.split_sections(BODY.replace('# Lend your books\n', ''))

    def test_html_comments_are_dropped(self):
        page = uc.split_sections('<!-- internal note -->\n' + BODY)
        self.assertEqual(page.title, 'Lend your books')


class StepsTests(unittest.TestCase):
    def test_name_and_text_without_doc_link(self):
        steps = uc.extract_steps(uc.split_sections(BODY).section('steps').markdown)
        self.assertEqual(len(steps), 2)
        self.assertEqual(steps[0]['name'], 'Add your books')
        self.assertEqual(steps[0]['text'], 'Scan them.')
        self.assertEqual(steps[1]['text'], 'Tap "Lend", then confirm.')

    def test_numbered_list_is_required(self):
        with self.assertRaisesRegex(uc.UsecaseError, 'numbered'):
            uc.extract_steps('Just a paragraph.')


class FaqTests(unittest.TestCase):
    def test_questions_and_plain_answers(self):
        faq = uc.extract_faq(uc.split_sections(BODY).section('faq').markdown)
        self.assertEqual(faq, [
            ('Is it free?', 'Yes. No ads. It is open source.'),
            ('Do I need an account?', 'No.'),
        ])


class PlainTextTests(unittest.TestCase):
    def test_strips_markdown(self):
        self.assertEqual(
            uc.markdown_to_plain('**Bold** and [a link](/x.html) and `code`'),
            'Bold and a link and code',
        )


class HtmlTweaksTests(unittest.TestCase):
    def test_arrow_is_hidden_from_screen_readers(self):
        self.assertEqual(
            uc.hide_arrows('<p>Text. → <a href="/x">Doc</a></p>'),
            '<p>Text. <span aria-hidden="true">→</span> <a href="/x">Doc</a></p>',
        )

    def test_french_spacing(self):
        self.assertEqual(
            uc.french_spacing('<p>Touchez « Prêter » : fait ? Oui ! <a href="x">a</a></p>'),
            '<p>Touchez «\u00a0Prêter\u00a0»\u00a0: fait\u00a0? Oui\u00a0! <a href="x">a</a></p>',
        )

    def test_french_spacing_leaves_urls_alone(self):
        html = '<a href="https://example.org/a?b=1">x</a>'
        self.assertEqual(uc.french_spacing(html), html)

    def test_step_ids(self):
        html = '<ol>\n<li>One</li>\n<li>Two</li>\n</ol>'
        self.assertEqual(
            uc.number_steps(html),
            '<ol>\n<li id="step-1">One</li>\n<li id="step-2">Two</li>\n</ol>',
        )


class LinkCheckTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = self.tmp.name
        os.makedirs(os.path.join(root, 'docs'))
        os.makedirs(os.path.join(root, 'blog', 'post'))
        with open(os.path.join(root, 'docs', 'lending.html'), 'w') as f:
            f.write('<h2 id="steps-to-lend">Steps</h2>')
        with open(os.path.join(root, 'blog', 'post', 'index.html'), 'w') as f:
            f.write('post')
        self.root = root

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_links_pass(self):
        html = ('<a href="/docs/lending.html#steps-to-lend">a</a>'
                '<a href="/docs/lending.html">b</a>'
                '<a href="/blog/post/">c</a>'
                '<a href="https://example.org/x#y">d</a>'
                '<a href="#faq">e</a>')
        self.assertEqual(uc.broken_internal_links(html, self.root), [])

    def test_missing_page_and_missing_anchor(self):
        html = ('<a href="/docs/nope.html">a</a>'
                '<a href="/docs/lending.html#gone">b</a>')
        self.assertEqual(
            uc.broken_internal_links(html, self.root),
            ['/docs/nope.html', '/docs/lending.html#gone'],
        )


class UrlTests(unittest.TestCase):
    def test_default_language_at_root(self):
        self.assertEqual(uc.usecase_url('pour', 'preter-ses-livres', 'fr', 'fr'),
                         '/pour/preter-ses-livres.html')

    def test_other_language_under_prefix(self):
        self.assertEqual(uc.usecase_url('for', 'lend-your-books', 'en', 'fr'),
                         '/en/for/lend-your-books.html')


if __name__ == '__main__':
    unittest.main()
