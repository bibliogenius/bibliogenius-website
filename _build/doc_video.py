"""Tutorial videos embedded in documentation guides.

A guide places a video with a line of its own in the Markdown source:

    {{video:bulk-shelving}}

The id points at an entry of `_docs/_videos.json`. An entry may carry a
`description` per language, one sentence on what the video shows, used in the
structured data. The page gets a native
`<video>` element (no third-party player, nothing fetched before the visitor
presses play), a captions track, a caption line stating where the footage
comes from and which app version it shows, and the transcript as text.

Files live in `media/tutorials/`: `<id>.<lang>.mp4`, `<id>.<lang>.vtt` and
`<id>.jpg` (poster). A language listed under `subtitled` has no video of its
own: it plays the original soundtrack with its captions switched on. The captions and posters are tracked; the mp4 files are
not (too heavy for the repository), so a missing mp4 is only a warning.
"""
import json
import os
import re
from html import escape

MEDIA_PATH = 'media/tutorials'
ORIGINAL_LANG = 'fr'

# Markdown wraps the lone directive line in a paragraph.
DIRECTIVE = re.compile(r'<p>\{\{video:([a-z0-9-]+)\}\}</p>')

MONTHS = {
    'fr': ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet',
           'août', 'septembre', 'octobre', 'novembre', 'décembre'],
    'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July',
           'August', 'September', 'October', 'November', 'December'],
    'es': ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio',
           'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'],
    'de': ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli',
           'August', 'September', 'Oktober', 'November', 'Dezember'],
}


class VideoError(ValueError):
    """A guide references a video the catalogue cannot serve."""


def load_catalogue(path):
    """Read the video catalogue; an absent file means no videos."""
    if not os.path.isfile(path):
        return {}
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def format_date(iso_date, lang):
    """'2026-12-07' as a human date in the page language."""
    year, month, day = (int(part) for part in iso_date.split('-'))
    name = MONTHS[lang][month - 1]
    if lang == 'en':
        return f'{name} {day}, {year}'
    if lang == 'es':
        return f'{day} de {name} de {year}'
    if lang == 'de':
        return f'{day}. {name} {year}'
    if lang == 'fr' and day == 1:
        return f'1er {name} {year}'
    return f'{day} {name} {year}'


def vtt_to_text(vtt):
    """The spoken text of a WebVTT file, cues joined into one paragraph."""
    lines = []
    for block in re.split(r'\n\s*\n', vtt.strip()):
        rows = block.strip().split('\n')
        if rows and rows[0].startswith('WEBVTT'):
            continue
        timing = next((i for i, row in enumerate(rows) if '-->' in row), None)
        if timing is None:
            continue
        lines.extend(row.strip() for row in rows[timing + 1:] if row.strip())
    return ' '.join(lines)


def _entry(catalogue, video_id, lang):
    entry = catalogue.get(video_id)
    if entry is None:
        raise VideoError(f'unknown video "{video_id}"')
    if lang not in entry.get('title', {}):
        raise VideoError(f'video "{video_id}" has no "{lang}" version')
    return entry


def audio_lang(entry, lang):
    """Language of the soundtrack served on a page in `lang`."""
    if lang in entry.get('subtitled', []):
        return entry.get('original', ORIGINAL_LANG)
    return lang


def caption_text(entry, lang, ui):
    """Where the footage comes from, and whether the voice is synthetic."""
    text = ui.get('video_caption', '').replace(
        '{date}', format_date(entry['recorded'], lang)
    ).replace('{version}', entry['app_version'])
    if lang in entry.get('dubbed', []) and ui.get('video_dubbed'):
        text = f'{text} {ui["video_dubbed"]}'
    if lang in entry.get('subtitled', []) and ui.get('video_subtitled'):
        text = f'{text} {ui["video_subtitled"]}'
    return text.strip()


def description_text(entry, lang, ui):
    """What the video shows, then where it comes from.

    Without a description of its own a video falls back to the caption,
    which is the same sentence for every video recorded on the same day.
    """
    shown = entry.get('description', {}).get(lang, '')
    text = f'{shown} {caption_text(entry, lang, ui)}'.strip()
    return text or entry['title'][lang]


def render_video(video_id, entry, lang, ui, root_path, transcript):
    """The <figure> that replaces a directive."""
    base = f'{root_path}{MEDIA_PATH}/{video_id}'
    title = escape(entry['title'][lang], quote=True)
    caption = escape(caption_text(entry, lang, ui))
    track_label = escape(ui.get('lang_name', lang), quote=True)
    sound = audio_lang(entry, lang)
    # Captions in another language than the soundtrack are shown from the start.
    track_default = ' default' if sound != lang else ''
    parts = [
        '<figure class="doc-video">',
        f'<video controls preload="none" playsinline'
        f' width="{int(entry["width"])}" height="{int(entry["height"])}"'
        f' poster="{base}.jpg" aria-label="{title}">',
        f'<source src="{base}.{sound}.mp4" type="video/mp4">',
        f'<track kind="captions" src="{base}.{lang}.vtt" srclang="{lang}"'
        f' label="{track_label}"{track_default}>',
        '</video>',
        f'<figcaption><strong>{title}.</strong> {caption}</figcaption>',
    ]
    if transcript:
        summary = escape(ui.get('video_transcript', 'Transcript'))
        parts.append(
            f'<details class="doc-video-transcript"><summary>{summary}</summary>'
            f'<p>{escape(transcript)}</p></details>'
        )
    parts.append('</figure>')
    return '\n'.join(parts)


def schema_node(video_id, entry, lang, ui, base_url, page_url, transcript):
    """schema.org VideoObject for one embedded video."""
    media = f'{base_url}/{MEDIA_PATH}/{video_id}'
    node = {
        '@type': 'VideoObject',
        '@id': f'{page_url}#video-{video_id}',
        'name': entry['title'][lang],
        'description': description_text(entry, lang, ui),
        'thumbnailUrl': f'{media}.jpg',
        'contentUrl': f'{media}.{audio_lang(entry, lang)}.mp4',
        'uploadDate': entry.get('published', entry['recorded']),
        'duration': f'PT{int(entry["duration"])}S',
        'inLanguage': audio_lang(entry, lang),
        'softwareVersion': entry['app_version'],
    }
    if transcript:
        node['transcript'] = transcript
    return node


def embed_videos(content_html, catalogue, lang, ui, root_path, site_dir,
                 base_url, page_url):
    """Replace every video directive of a rendered guide.

    Returns the HTML, the VideoObject nodes of the page, and the warnings
    (video files missing locally). Raises VideoError on an unknown id, a
    language the video does not exist in, or a missing captions file.
    """
    nodes = []
    warnings = []

    def replace(match):
        video_id = match.group(1)
        entry = _entry(catalogue, video_id, lang)
        media_dir = os.path.join(site_dir, *MEDIA_PATH.split('/'))
        vtt_path = os.path.join(media_dir, f'{video_id}.{lang}.vtt')
        if not os.path.isfile(vtt_path):
            raise VideoError(f'missing captions {MEDIA_PATH}/{video_id}.{lang}.vtt')
        with open(vtt_path, encoding='utf-8') as f:
            transcript = vtt_to_text(f.read())
        for name in (f'{video_id}.{audio_lang(entry, lang)}.mp4', f'{video_id}.jpg'):
            if not os.path.isfile(os.path.join(media_dir, name)):
                warnings.append(f'missing {MEDIA_PATH}/{name}')
        nodes.append(schema_node(
            video_id, entry, lang, ui, base_url, page_url, transcript
        ))
        return render_video(video_id, entry, lang, ui, root_path, transcript)

    return DIRECTIVE.sub(replace, content_html), nodes, warnings
