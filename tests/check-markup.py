#!/usr/bin/env python3
"""Fails if a page of the built site (.vitepress/dist) shows Markdown marks: ** or the {#anchor} of a heading.

Run `npm run build` first.
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, '.vitepress', 'dist')


def main():
    if not os.path.isdir(DIST):
        sys.exit('Run npm run build first.')
    pages = marks = 0
    for folder, _, files in os.walk(DIST):
        for name in files:
            if not name.endswith('.html'):
                continue
            path = os.path.join(folder, name)
            with open(path, encoding='utf-8') as page:
                text = re.sub(r'<(pre|code|script|style)\b.*?</\1>', '`', page.read(), flags=re.S)
            text = html.unescape(re.sub(r'<[^>]+>', '', text))
            pages += 1
            for found in re.findall(r'.{0,20}(?:\*\*|\{#[^}]*\}).{0,20}', text):
                marks += 1
                print(f'{os.path.relpath(path, DIST)}: {found.strip()}')
    print(f'{pages} pages, {marks} marks shown.')
    sys.exit(1 if marks or not pages else 0)


if __name__ == '__main__':
    main()
