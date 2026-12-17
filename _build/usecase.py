"""Use-case pages ("situation" pages): parsing and checks.

A use-case page starts from a reader's situation ("I lend my books and lose
track of them"), walks through a short scenario in the app and links each step
to the guide section that covers it. Sources live in
`_usecases/{id}/{lang}.md`; `build.py` renders them (see `build_usecases`).

The body is Markdown with a fixed shape, so the build can derive the HowTo and
FAQPage structured data from it and refuse a page that drops a section:

    # Page title (the h1)

    Lead paragraph: the self-contained answer, quotable as is.

    ## Who is it for? {#for-whom}
    ## How do you do it, in 10 minutes? {#steps}     (numbered list)
    ## What do you gain? {#benefits}
    ## What can the app not do yet? {#limits}       (never optional)
    ## Frequently asked questions {#faq}            (### question, then answer)
    ## Where to learn more? {#more}                 (optional)

Section headings are free text, written as questions in the page language;
the `{#id}` suffix is the stable, language-independent key.
"""

import os
import re
from collections import namedtuple

REQUIRED_SECTIONS = ('for-whom', 'steps', 'benefits', 'limits', 'faq')
OPTIONAL_SECTIONS = ('more',)

Section = namedtuple('Section', 'id heading markdown')


class UsecaseError(Exception):
    """A use-case source does not have the shape the template needs."""


class UsecasePage:
    def __init__(self, title, lead, sections):
        self.title = title
        self.lead = lead
        self.sections = sections

    def section(self, section_id):
        for s in self.sections:
            if s.id == section_id:
                return s
        return None


_COMMENT_RE = re.compile(r'<!--.*?-->', re.S)
_SECTION_RE = re.compile(r'^## (.+?)\s*\{#([\w-]+)\}\s*$')


def split_sections(body):
    """Split a use-case body into its title, lead and keyed sections."""
    lines = _COMMENT_RE.sub('', body).strip().split('\n')
    title = None
    lead_lines = []
    sections = []
    current = None
    for line in lines:
        if title is None:
            if line.startswith('# '):
                title = line[2:].strip()
            elif line.strip():
                raise UsecaseError('the body must open with a "# " title')
            continue
        if line.startswith('## '):
            match = _SECTION_RE.match(line)
            if not match:
                raise UsecaseError(f'section heading without an {{#id}}: {line}')
            heading, section_id = match.group(1), match.group(2)
            if section_id not in REQUIRED_SECTIONS + OPTIONAL_SECTIONS:
                raise UsecaseError(f'unknown section id: {section_id}')
            if any(s[0] == section_id for s in sections):
                raise UsecaseError(f'duplicate section id: {section_id}')
            current = [section_id, heading, []]
            sections.append(current)
            continue
        if current is None:
            lead_lines.append(line)
        else:
            current[2].append(line)
    if title is None:
        raise UsecaseError('missing "# " title')
    missing = [s for s in REQUIRED_SECTIONS if not any(x[0] == s for x in sections)]
    if missing:
        raise UsecaseError('missing section(s): ' + ', '.join(missing))
    return UsecasePage(
        title,
        '\n'.join(lead_lines).strip(),
        [Section(i, h, '\n'.join(md).strip()) for i, h, md in sections],
    )


_LINK_RE = re.compile(r'\[([^\]]*)\]\([^)]*\)')
_DOC_LINK_TAIL_RE = re.compile(r'\s*→\s*\[[^\]]*\]\([^)]*\)\s*$')
_STEP_RE = re.compile(r'^\d+\.\s+(.*)$')
_STEP_NAME_RE = re.compile(r'^\*\*(.+?)\*\*\s*(.*)$', re.S)


def markdown_to_plain(text):
    """Inline Markdown to plain text, for structured data values."""
    text = _LINK_RE.sub(r'\1', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    text = re.sub(r'(?<!\w)\*(.+?)\*(?!\w)', r'\1', text)
    text = re.sub(r'`([^`]*)`', r'\1', text)
    return ' '.join(text.split())


def extract_steps(markdown_text):
    """HowTo steps from the numbered list of the scenario section.

    Each item reads `**Short name.** What to do. → [Guide](/docs/x.html#y)`.
    The bold lead becomes the step name; the doc link at the end is dropped
    from the step text, it is navigation, not an instruction.
    """
    items = []
    for line in markdown_text.split('\n'):
        match = _STEP_RE.match(line)
        if match:
            items.append(match.group(1))
        elif items and line.strip():
            items[-1] += ' ' + line.strip()
    if not items:
        raise UsecaseError('the steps section needs a numbered list')
    steps = []
    for item in items:
        item = _DOC_LINK_TAIL_RE.sub('', item)
        match = _STEP_NAME_RE.match(item)
        if match:
            name, text = match.group(1).strip().rstrip('.'), match.group(2)
        else:
            name, text = markdown_to_plain(item), item
        steps.append({'name': markdown_to_plain(name), 'text': markdown_to_plain(text)})
    return steps


def extract_faq(markdown_text):
    """(question, plain answer) pairs from `### question` blocks."""
    pairs = []
    question = None
    answer = []
    for line in markdown_text.split('\n'):
        if line.startswith('### '):
            if question is not None:
                pairs.append((question, markdown_to_plain(' '.join(answer))))
            question = line[4:].strip()
            answer = []
        elif question is not None and line.strip():
            answer.append(line.strip())
    if question is not None:
        pairs.append((question, markdown_to_plain(' '.join(answer))))
    return pairs


def hide_arrows(html):
    """The arrow before a guide link is decoration: keep it out of speech."""
    return html.replace('→', '<span aria-hidden="true">→</span>')


def french_spacing(html):
    """Non-breaking spaces inside guillemets and before ? ! : ; in French text.

    Without them a line can end on a lone "«" or start with "?". Only spaces
    between a character and the mark are touched, so tags are left intact.
    """
    html = html.replace('« ', '«\u00a0').replace(' »', '\u00a0»')
    return re.sub(r'(?<=\S) ([?!:;])(?=[\s<]|$)', '\u00a0\\1', html)


def number_steps(html):
    """Give each scenario step an id, so a HowToStep can point at it."""
    counter = iter(range(1, 1000))
    return re.sub(r'<li>', lambda m: f'<li id="step-{next(counter)}">', html)


_HREF_RE = re.compile(r'href="(/(?!/)[^"]*)"')


def broken_internal_links(html, site_dir):
    """Root-relative links whose page or anchor does not exist in the build."""
    broken = []
    for href in _HREF_RE.findall(html):
        path, _, fragment = href.partition('#')
        if path.endswith('/'):
            path += 'index.html'
        target = os.path.join(site_dir, path.lstrip('/'))
        if not os.path.isfile(target):
            broken.append(href)
            continue
        if fragment:
            with open(target, encoding='utf-8') as f:
                if f'id="{fragment}"' not in f.read():
                    broken.append(href)
    return broken


def usecase_url(segment, slug, lang, default_lang):
    """URL path of a use-case page: /usage/x.html, /en/use-case/y.html."""
    if lang == default_lang:
        return f'/{segment}/{slug}.html'
    return f'/{lang}/{segment}/{slug}.html'
