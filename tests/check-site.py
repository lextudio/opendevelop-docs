#!/usr/bin/env python3
"""Follows every link of the running site and reports pages and anchors that do not exist.

  tests/check-site.py [URL, default http://localhost:8787]

Start the site first, as Cloudflare serves it: npm run build && npx wrangler dev
"""
import re, sys, urllib.error, urllib.parse, urllib.request
from html import unescape

site = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8787").rstrip("/")
pages, problems, links, queue = {}, [], [], ["/"]
while queue:
    path = queue.pop()
    if path in pages:
        continue
    try:
        with urllib.request.urlopen(site + path, timeout=30) as response:
            is_page = response.headers.get_content_type() == "text/html"
            html = response.read().decode() if is_page else ""
    except urllib.error.HTTPError as error:
        pages[path] = set()
        problems.append(f"{error.code} {path}")
        continue
    pages[path] = {unescape(i) for i in re.findall(r'\sid="([^"]+)"', html)}
    for href in re.findall(r'<a\s[^>]*?href="([^"]+)"', html):
        target = urllib.parse.urlsplit(urllib.parse.urljoin(site + path, unescape(href)))
        if f"{target.scheme}://{target.netloc}" != site:
            continue
        links.append((path, target.path, urllib.parse.unquote(target.fragment)))
        queue.append(target.path)
for source, target, anchor in sorted(set(links)):
    if anchor and anchor not in pages[target]:
        problems.append(f"no #{anchor} in {target}, linked from {source}")
print(*problems, f"{len(pages)} pages, {len(set(links))} links, {len(problems)} problems", sep="\n")
sys.exit(1 if problems or len(pages) < 2 else 0)
