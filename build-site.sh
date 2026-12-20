#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
test ! -e _site
python3 generate_site.py
mkdir _site
cp -- *.html site.css style.css favicon.svg sitemap.xml robots.txt .nojekyll packages.js _site/
cp -r -- screenshots _site/
test -f _site/index.html && test -f _site/en.html && test -f _site/download.html && test -f _site/desktop-en.html
test -f _site/screenshots/desktop-remote-ru-1320x820.png
echo "STATIC ARTIFACT: PASS ($(find _site -type f | wc -l) files)"
