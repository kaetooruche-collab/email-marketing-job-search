#!/usr/bin/env node
// Run before every portfolio deploy:  node scripts/portfolio/preflight.js
// 1. Refuses (exit 1) if the LIVE site serves files that portfolio-site/ lacks,
//    because a deploy replaces the whole site and would delete them.
// 2. Refuses if the repo page breaks the claim rules (HIBARR, "pharmacist", A/B testing).
// 3. Refuses if the repo page references files that are missing from the repo.
// Warns (does not block) on files that exist in both but differ, and on count figures.
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path'); const crypto = require('crypto');
const LIVE = process.env.LIVE_URL || 'https://kaeto-oruche-email-marketing.netlify.app/';
const ROOT = path.resolve(__dirname, '../../portfolio-site');
const errors = [], warnings = [];
// Netlify injects a comment and a script tag when serving HTML; ignore them when comparing.
const norm = b => { let t = Buffer.isBuffer(b) ? b.toString('latin1') : b;
  t = t.replace(/<!-- This site is hosted on Netlify[\s\S]*?-->\s*/g, '').replace(/<script async src="\/\.netlify\/scripts\/hud[^>]*>\s*<\/script>\s*/g, '');
  return Buffer.from(t, 'latin1'); };
const sha = b => crypto.createHash('sha256').update(norm(b)).digest('hex');

function refs(html, fromRel) {
  const out = new Set(); const dir = path.posix.dirname(fromRel);
  const add = u => { u = u.split('#')[0].split('?')[0].trim();
    if (!u || /^(https?:|mailto:|tel:|data:|javascript:|\/\/)/i.test(u)) return;
    out.add(path.posix.normalize(u.startsWith('/') ? u.slice(1) : path.posix.join(dir === '.' ? '' : dir, u))); };
  for (const m of html.matchAll(/(?:src|href|poster)="([^"]+)"/g)) add(m[1]);
  for (const m of html.matchAll(/url\(["']?([^"')]+)/g)) add(m[1]);
  return [...out].filter(f => /\.[a-z0-9]{2,5}$/i.test(f));
}

// ---- repo side ----
const repoFiles = []; (function walk(d) { for (const f of fs.readdirSync(d)) { const p = path.join(d, f);
  if (f === '.netlify') continue; fs.statSync(p).isDirectory() ? walk(p) : repoFiles.push(path.relative(ROOT, p).split(path.sep).join('/')); } })(ROOT);
const repoSet = new Set(repoFiles);
for (const f of repoFiles.filter(f => f.endsWith('.html'))) {
  const t = fs.readFileSync(path.join(ROOT, f), 'utf8');
  const visible = t.replace(/<(script|style)[^>]*>[\s\S]*?<\/\1>/g, '');
  for (const [re, label] of [[/hibarr/i, 'names HIBARR'], [/pharmacist/i, 'says "pharmacist"'], [/a\/b[\s-]*test|split[\s-]test|\ba\/b\b/i, 'claims A/B testing']])
    if (re.test(visible)) errors.push(`${f}: ${label}`);
  if (/\b(245|85,000|91,000)\b/.test(visible)) warnings.push(`${f}: contains a campaign/contact count (245 / 85,000 / 91,000)`);
  for (const r of refs(t, f)) if (!repoSet.has(r)) errors.push(`${f}: references ${r} which is not in the repo`);
}

// ---- live side ----
(async () => {
  const b = await chromium.launch(); const page = await b.newPage();
  const queue = ['index.html'], seen = new Set(); let reached = 0;
  while (queue.length) {
    const rel = queue.shift(); if (seen.has(rel)) continue; seen.add(rel);
    let body = null, exists = true;
    try { const r = await page.goto(new URL(rel === 'index.html' ? '' : rel, LIVE).href, { waitUntil: 'commit' });
      if (!r.ok()) exists = false; else body = await r.body(); }
    catch (e) { exists = /Download is starting/.test(e.message); }   // PDFs download instead of navigating
    if (!exists) { if (rel !== 'index.html') warnings.push(`live page references ${rel} but it 404s live (already broken)`); continue; }
    reached++;
    if (!repoSet.has(rel)) errors.push(`LIVE serves ${rel} but the repo lacks it: a deploy would delete it`);
    else if (body && sha(body) !== sha(fs.readFileSync(path.join(ROOT, rel)))) warnings.push(`${rel} differs from live (expected if you edited it)`);
    if (body && /\.html?$/.test(rel)) for (const r of refs(body.toString(), rel)) queue.push(r);
  }
  await b.close();
  console.log(`live files reached: ${reached}; repo files: ${repoFiles.length}`);
  warnings.forEach(w => console.log('WARN  ' + w)); errors.forEach(e => console.log('ERROR ' + e));
  if (errors.length) { console.log(`\nBLOCKED: ${errors.length} problem(s). Do not deploy.`); process.exit(1); }
  console.log('\nOK to deploy.');
})();
