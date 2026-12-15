#!/usr/bin/env python3
"""還在用舊式頁首（<header class="site"> 裡是沒有 class 的 <nav>）的頁面：補上手機用的漢堡選單，並把法務頁的表格包進可橫向捲動的容器。
公司首頁、/services/、/legal/**、/seven-minutes/** 用的是這種頁首（熟客簿產品頁走 site_chrome.py，不經過這支）。
可重複執行：已處理過的頁面不會再改。新增這類頁面後跑一次：python3 tools/legacy_menu.py"""
import re, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg>'
HEAD = re.compile(r'(<header class="site">\s*<div class="wrap">\s*<a class="logo".*?</a>\s*)<nav>(.*?)</nav>', re.S)
n = 0
for p in sorted(glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True)):
    s = open(p, encoding='utf-8').read(); o = s
    m = HEAD.search(s)
    if m:
        links = ''.join(re.findall(r'<a\b.*?</a>', m.group(2), re.S))
        label = '開啟選單' if re.search(r'<html[^>]*lang="zh', s) else 'Menu'
        s = s[:m.start()] + m.group(1) + '<nav class="old">' + m.group(2) + '</nav>\n    <details class="menu old"><summary aria-label="' + label + '">' + ICON + '</summary>\n      <div class="sheet">' + links + '</div>\n    </details>' + s[m.end():]
    if 'class="legal-body' in s:
        s = re.sub(r'(?<!<div class="tablewrap">)(<table\b.*?</table>)', r'<div class="tablewrap">\1</div>', s, flags=re.S)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); n += 1; print('updated', os.path.relpath(p, ROOT))
print(n, 'files')
