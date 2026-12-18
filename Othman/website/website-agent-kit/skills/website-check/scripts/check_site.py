#!/usr/bin/env python3
"""Check local static HTML/CSS references without network access or dependencies."""

import argparse
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []
        self.ids = []
        self.title = []
        self.in_title = False
        self.h1 = 0
        self.lang = False
        self.viewport = False
        self.description = False
        self.noindex = False
        self.base_href = None
        self.missing_alt = 0
        self.forms = 0
        self.inline_css = []
        self.in_style = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids.append(a['id'])
        if tag == 'a' and a.get('name'):
            self.ids.append(a['name'])
        self.in_title = self.in_title or tag == 'title'
        self.in_style = self.in_style or tag == 'style'
        self.h1 += tag == 'h1'
        self.forms += tag == 'form'
        self.lang = self.lang or (tag == 'html' and bool(a.get('lang')))
        self.missing_alt += tag == 'img' and 'alt' not in a
        if tag == 'base' and a.get('href') and self.base_href is None:
            self.base_href = a['href']
        if tag == 'meta':
            name = a.get('name', '').lower()
            self.viewport = self.viewport or (name == 'viewport' and bool(a.get('content')))
            self.description = self.description or (name == 'description' and bool(a.get('content')))
            if name == 'robots':
                self.noindex = 'noindex' in a.get('content', '').lower()
            if a.get('property') in ('og:image', 'og:url') and a.get('content'):
                self.refs.append(a['content'])
        # Do not treat <base href> itself as a file to be fetched.
        for key in ('src', 'href', 'action', 'poster'):
            if tag != 'base' and a.get(key):
                self.refs.append(a[key])
        if tag == 'input' and a.get('name') == 'redirect' and a.get('value'):
            self.refs.append(a['value'])
        if a.get('srcset') and 'data:' not in a['srcset']:
            self.refs.extend(item.strip().split()[0] for item in a['srcset'].split(',') if item.strip())
        if a.get('style'):
            self.inline_css.append(a['style'])

    handle_startendtag = handle_starttag

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        if tag == 'style':
            self.in_style = False

    def handle_data(self, data):
        if self.in_title:
            self.title.append(data)
        if self.in_style:
            self.inline_css.append(data)


def css_refs(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    urls = [match.group(2).strip() for match in re.finditer(r'url\(\s*([\'"]?)(.*?)\1\s*\)', css, re.I | re.S)]
    urls.extend(match.group(2) for match in re.finditer(r'@import\s+([\'"])(.*?)\1', css, re.I))
    return urls


def check_site(public, base_url):
    origin = urlsplit(base_url)
    if origin.scheme not in ('http', 'https') or not origin.netloc or origin.path not in ('', '/') or origin.query or origin.fragment:
        raise ValueError('--base-url muss eine HTTP(S)-Domain ohne Unterpfad sein')
    root = public.resolve()
    if not root.is_dir() or not (root / 'index.html').is_file():
        raise ValueError('Webordner fehlt oder enthält keine index.html')
    pages, refs, findings = {}, [], []
    external = set()
    reference_count = 0

    def finding(level, path, message):
        findings.append({'level': level, 'file': path.relative_to(root).as_posix(), 'message': message})

    html_files = sorted(root.rglob('*.html'))
    css_files = sorted(root.rglob('*.css'))
    for path in html_files:
        page = Page()
        page.feed(path.read_text(encoding='utf-8'))
        pages[path.resolve()] = page
        document_url = urljoin(base_url.rstrip('/') + '/', path.relative_to(root).as_posix())
        effective_url = urljoin(document_url, page.base_href) if page.base_href else document_url
        refs.extend((path, ref, effective_url) for ref in page.refs)
        refs.extend((path, ref, effective_url) for css in page.inline_css for ref in css_refs(css))
        for name, count in Counter(page.ids).items():
            if count > 1:
                finding('error', path, f'Doppelte ID oder Ankername: {name}')
        if not ''.join(page.title).strip():
            finding('error', path, 'Seitentitel fehlt')
        for valid, message in [
            (page.lang, 'HTML-Sprache fehlt'),
            (page.viewport, 'Viewport-Angabe fehlt'),
            (page.description or page.noindex, 'Meta-Beschreibung fehlt'),
            (page.h1 == 1, f'Erwartet eine H1, gefunden: {page.h1}'),
            (not page.missing_alt, f'Bilder ohne alt-Attribut: {page.missing_alt}'),
        ]:
            if not valid:
                finding('warning', path, message)
        if page.forms:
            finding('warning', path, 'Formular vorhanden: Zustellung und externe Dienste nicht lokal geprüft')

    for path in css_files:
        source_url = urljoin(base_url.rstrip('/') + '/', path.relative_to(root).as_posix())
        refs.extend((path, ref, source_url) for ref in css_refs(path.read_text(encoding='utf-8')))

    for source, raw, source_url in refs:
        raw = unescape(raw).strip()
        if not raw:
            continue
        parsed = urlsplit(urljoin(source_url, raw))
        if parsed.scheme not in ('http', 'https'):
            continue
        if parsed.netloc != origin.netloc:
            external.add(f'{parsed.scheme}://{parsed.netloc}')
            continue
        reference_count += 1
        target = (root / unquote(parsed.path).lstrip('/')).resolve()
        try:
            target.relative_to(root)
        except ValueError:
            finding('error', source, f'Verweis verlässt den Webordner: {raw}')
            continue
        if target.is_dir():
            target /= 'index.html'
        if not target.is_file():
            finding('error', source, f'Lokales Ziel fehlt: {raw}')
            continue
        if parsed.fragment and target in pages and unquote(parsed.fragment) not in pages[target].ids:
            # Text fragments are browser features, not HTML IDs.
            fragment_id = unquote(parsed.fragment).split(':~:', 1)[0]
            if fragment_id and fragment_id not in pages[target].ids:
                finding('error', source, f'Sprungziel fehlt: {raw}')

    errors = sum(item['level'] == 'error' for item in findings)
    warnings = sum(item['level'] == 'warning' for item in findings)
    return {
        'checked_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'public_directory': public.as_posix(),
        'base_url': base_url,
        'summary': {'html_files': len(html_files), 'css_files': len(css_files), 'local_references': reference_count, 'errors': errors, 'warnings': warnings},
        'findings': findings,
        'external_origins_not_checked': sorted(external),
        'limits': ['Keine Netzwerkzugriffe', 'Keine Browser- oder JavaScript-Prüfung', 'Keine Formularzustellung', 'Kein vollständiger HTML/CSS-Validator', 'Keine dynamischen Routen oder serverseitigen Weiterleitungen'],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--public', type=Path, default=Path('public'), help='Lokaler Webordner (Standard: public)')
    parser.add_argument('--base-url', required=True, help='Website-Ursprung, z. B. https://example.com')
    parser.add_argument('--json', type=Path, help='Optionaler Pfad für den vollständigen JSON-Bericht')
    args = parser.parse_args()
    if args.json:
        output = args.json.resolve()
        root = args.public.resolve()
        try:
            output.relative_to(root)
        except ValueError:
            pass
        else:
            parser.error('Prüfberichte außerhalb des öffentlichen Webordners speichern')
        if output.exists() and output.suffix.lower() != '.json':
            parser.error('Bestehende Dateien dürfen nur mit Endung .json ersetzt werden')
    try:
        report = check_site(args.public, args.base_url)
        if args.json:
            args.json.parent.mkdir(parents=True, exist_ok=True)
            args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))
    s = report['summary']
    print(f"Geprüft: {s['html_files']} HTML, {s['css_files']} CSS, {s['local_references']} lokale Verweise. Fehler: {s['errors']}; Warnungen: {s['warnings']}.")
    for item in report['findings'][:20]:
        print(f"{item['level'].upper()}: {item['file']}: {item['message']}")
    if len(report['findings']) > 20:
        print('Weitere Meldungen im JSON-Bericht; Ausgabe auf 20 begrenzt.')
    print('Nicht geprüft: Browserdarstellung, externe Dienste und Formularzustellung.')
    if args.json:
        print(f'Bericht: {args.json}')
    return 1 if s['errors'] else 0


if __name__ == '__main__':
    sys.exit(main())
