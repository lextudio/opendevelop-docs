#!/usr/bin/env python3
"""Compose a poster from captured #184 screenshots without changing their pixels."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[2]
assets = root / 'public' / 'openavalon'
screens = assets / 'screenshots'

def image(name: str) -> str:
    return 'screenshots/' + name

def asset(name: str) -> str:
    return name

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2400" height="1500" viewBox="0 0 2400 1500">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0c1b33"/><stop offset=".58" stop-color="#112c4a"/><stop offset="1" stop-color="#104b5b"/></linearGradient>
 <linearGradient id="line"><stop stop-color="#5485f2"/><stop offset="1" stop-color="#32d2c3"/></linearGradient>
 <clipPath id="desktop"><rect x="102" y="384" width="1060" height="795" rx="18"/></clipPath>
 <clipPath id="browser"><rect x="414" y="941" width="810" height="456" rx="13"/></clipPath>
 <clipPath id="ios"><rect x="1328" y="378" width="382" height="831" rx="26"/></clipPath>
 <clipPath id="android"><rect x="1840" y="378" width="382" height="849" rx="26"/></clipPath>
</defs>
<rect width="2400" height="1500" fill="url(#bg)"/>
<circle cx="2310" cy="100" r="470" fill="#2db9c2" opacity=".08"/>
<path d="M0 1390 C600 1170 780 1610 1500 1410 S2200 1290 2400 1350" fill="none" stroke="#49d1cf" stroke-width="2" opacity=".18"/>
<image x="90" y="80" width="112" height="112" xlink:href="{asset('mark-512.png')}"/>
<text x="232" y="145" fill="#fff" font-family="Arial,sans-serif" font-size="72" font-weight="700" letter-spacing="-2">OpenAvalon</text>
<text x="234" y="190" fill="#a9e9e2" font-family="Arial,sans-serif" font-size="23" font-weight="700" letter-spacing="4">OPEN SOURCE  /  .NET UI FRAMEWORK</text>
<text x="90" y="275" fill="#fff" font-family="Arial,sans-serif" font-size="54" font-weight="700" letter-spacing="-1">Familiar WPF. More possibilities.</text>
<text x="94" y="322" fill="#c0d8e7" font-family="Arial,sans-serif" font-size="26">One XAML view across desktop, mobile and the web.</text>
<rect x="90" y="372" width="1084" height="819" rx="27" fill="#061322" stroke="#557187" stroke-width="3"/>
<image x="102" y="384" width="1060" height="795" preserveAspectRatio="xMidYMid meet" clip-path="url(#desktop)" xlink:href="{image('macos-preview184.png')}"/>
<rect x="402" y="929" width="834" height="480" rx="22" fill="#071522" stroke="#658298" stroke-width="3"/>
<image x="414" y="941" width="810" height="456" preserveAspectRatio="xMidYMid meet" clip-path="url(#browser)" xlink:href="{image('browser-preview184.jpg')}"/>
<rect x="1315" y="365" width="408" height="857" rx="36" fill="#071522" stroke="#638092" stroke-width="3"/>
<image x="1328" y="378" width="382" height="831" preserveAspectRatio="xMidYMid meet" clip-path="url(#ios)" xlink:href="{image('ios-preview184.png')}"/>
<rect x="1827" y="365" width="408" height="875" rx="36" fill="#071522" stroke="#638092" stroke-width="3"/>
<image x="1840" y="378" width="382" height="849" preserveAspectRatio="xMidYMid meet" clip-path="url(#android)" xlink:href="{image('android-preview184.png')}"/>
<g fill="#f3fbff" font-family="Arial,sans-serif" font-size="26" font-weight="700"><text x="94" y="1244">macOS</text><text x="415" y="1455">WebAssembly</text><text x="1328" y="1282">iOS</text><text x="1840" y="1298">Android</text></g>
<g fill="#a7c2d1" font-family="Arial,sans-serif" font-size="20"><text x="94" y="1277">Desktop · Apple silicon</text><text x="1328" y="1316">Mobile</text><text x="1840" y="1332">Mobile</text></g>
<rect x="1328" y="1370" width="904" height="3" fill="url(#line)"/>
<text x="1328" y="1422" fill="#b7d1db" font-family="Arial,sans-serif" font-size="21">Actual captures · OpenAvalon preview</text>
<text x="1328" y="1455" fill="#b7d1db" font-family="Arial,sans-serif" font-size="21">opendevelop.net/openavalon</text>
</svg>'''
out = assets / 'poster-preview184.svg'
out.write_text(svg, encoding='utf-8')
subprocess.run(['rsvg-convert', str(out), '-o', str(assets / 'poster-preview184.png')], check=True)
