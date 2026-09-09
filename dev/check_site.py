#!/usr/bin/env python3
"""Follow local links in a built site, including anchors and asset references.

A missing page, setup asset, or download interrupts a learner's investigation.
Check those destinations directly rather than comparing counts of output files.
External URLs and URLs assembled by JavaScript need separate browser checks.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

ROOT = Path(__file__).resolve().parent.parent


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        for key in ('href', 'src'):
            if attrs.get(key):
                self.links.append(attrs[key])


def check_site(root: Path) -> list[str]:
    root = root.resolve()
    pages = {p.resolve(): Page(p.read_text()) for p in root.rglob('*.html')}
    failures = []
    if root / 'index.html' not in pages:
        failures.append('No homepage was built.')
    for path, page in pages.items():
        for raw in page.links:
            url = urlsplit(raw)
            if url.scheme or url.netloc or raw.startswith('//'):
                continue
            # Absolute paths would leave the repository prefix on GitHub Pages.
            if url.path.startswith('/'):
                failures.append(f'{path.relative_to(root)}: site-root path {raw}')
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if target.is_dir():
                target /= 'index.html'
            if not target.is_relative_to(root):
                failures.append(f'{path.relative_to(root)}: link leaves the site: {raw}')
            elif not target.exists():
                failures.append(f'{path.relative_to(root)}: missing {raw}')
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                failures.append(f'{path.relative_to(root)}: missing anchor {raw}')
    return sorted(set(failures))


def main():
    failures = check_site(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'site')
    for failure in failures:
        print(failure)
    if not failures:
        print('Built pages, local links, anchors, and referenced assets resolve.')
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
