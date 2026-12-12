#!/usr/bin/env bash
# Rebuild generated portfolio assets from their sources, so nothing is hand-copied.
#   CV PDF   <- evidence/cv/cv-source.html
#   og image <- scripts/portfolio/og-source.html
set -euo pipefail
cd "$(dirname "$0")/../.."
node scripts/portfolio/render-pdf.js evidence/cv/cv-source.html portfolio-site/assets/Kaeto-Oruche-CV.pdf
pages=$(pdfinfo portfolio-site/assets/Kaeto-Oruche-CV.pdf | awk '/^Pages:/{print $2}')
[ "$pages" = "1" ] || { echo "CV is $pages pages, must be 1" >&2; exit 1; }
node -e "
const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
await p.goto('file://'+path.resolve('scripts/portfolio/og-source.html'));
await p.screenshot({path:'portfolio-site/assets/og.png'});await b.close();})();"
echo "built CV (1 page) and og.png"
