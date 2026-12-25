#!/usr/bin/env python3
"""Fails if an address or anchor in tests/urls.txt is missing from the built site (.vitepress/dist).

Run `npm run build` first. With --update, writes the current list instead (after adding pages or headings on purpose).
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, '.vitepress', 'dist')
LIST = os.path.join(ROOT, 'tests', 'urls.txt')


def current():
    found = set()
    for folder, _, files in os.walk(DIST):
        for name in files:
            if not name.endswith('.html') or name == '404.html':
                continue
            path = os.path.join(folder, name)
            url = '/' + os.path.relpath(path, DIST).replace(os.sep, '/')
            url = re.sub(r'(^|/)index\.html$', r'\1', url).removesuffix('.html')
            found.add(url)
            with open(path, encoding='utf-8') as page:
                for anchor in re.findall(r'<(?:h[1-6]|a)\b[^>]* id="([^"]+)"', page.read()):
                    found.add(url + '#' + anchor)
    return found


def main():
    if not os.path.isdir(DIST):
        sys.exit('Run npm run build first.')
    urls = current()
    if '--update' in sys.argv:
        with open(LIST, 'w', encoding='utf-8') as out:
            out.write('\n'.join(sorted(urls)) + '\n')
        print(f'Wrote {len(urls)} addresses and anchors to tests/urls.txt.')
        return
    with open(LIST, encoding='utf-8') as listed:
        expected = {line.strip() for line in listed if line.strip()}
    missing = sorted(expected - urls)
    for url in missing:
        print('missing:', url)
    added = len(urls - expected)
    print(f'{len(expected) - len(missing)} of {len(expected)} listed addresses and anchors found; {added} new ones not listed.')
    sys.exit(1 if missing else 0)


if __name__ == '__main__':
    main()
