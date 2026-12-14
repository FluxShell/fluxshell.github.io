#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
test ! -e _site
python3 refresh-data.py "$@"
mkdir _site
cp -- index.html en.html download.html download-en.html docs.html docs-en.html packages.html packages-en.html changelog.html changelog-en.html packages.js style.css favicon.svg sitemap.xml robots.txt privacy.html privacy-en.html .nojekyll _site/
test "$(find _site -maxdepth 1 -type f | wc -l)" -eq 18
echo "STATIC ARTIFACT: PASS"
