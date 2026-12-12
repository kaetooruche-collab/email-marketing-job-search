// Usage: node scripts/portfolio/render-pdf.js <input.html> <output.pdf>
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [inp, out] = process.argv.slice(2);
  if (!inp || !out) { console.error('usage: render-pdf.js in.html out.pdf'); process.exit(2); }
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(inp));
  await p.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
