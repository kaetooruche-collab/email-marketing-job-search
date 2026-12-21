# Portfolio: how it is built and deployed

Site: https://kaeto-oruche-email-marketing.netlify.app (Netlify site id 8248871a-463e-4e73-b4a1-7ea64c1c099d)

**The repo is the only source.** Everything the site serves lives in `portfolio-site/`.
Anything uploaded to Netlify by hand and not saved here is deleted by the next deploy
(a deploy replaces the whole site). That is how the SMOL carousel was lost on 2026-12-12.

## Every change
1. Edit files in `portfolio-site/`. The CV is not edited there: change `evidence/cv/cv-source.html`.
2. `./scripts/portfolio/build-assets.sh` rebuilds the CV PDF (must be 1 page) and `og.png`.
3. `node scripts/portfolio/preflight.js` must print `OK to deploy`. It blocks if:
   - the live site serves a file the repo lacks, or
   - the page names HIBARR, says "pharmacist", or claims A/B testing, or
   - the page references a file that is not in the repo.
   (It warns on campaign/contact counts and on files that differ from live.)
4. Deploy (one of):
   - **Automatic (recommended):** link the site to GitHub, see below. Pushing to the production branch deploys.
   - **Manual:** ask Claude to deploy, or run the Netlify CLI from `portfolio-site/`.

## Linking Netlify to GitHub (one-time, needs the owner)
Netlify -> the site -> Site configuration -> Build & deploy -> Continuous deployment -> Link repository
-> GitHub -> `kaetooruche-collab/email-marketing-job-search`. Production branch: `claude/blissful-turing-awwbgt` (the repo's default branch; there is no `main`).
Build command: empty. Publish directory: `portfolio-site` (also set in `netlify.toml`).
The portfolio work has been fast-forwarded into the default branch, so it already holds the live site. Netlify only rebuilds when `portfolio-site/` or `netlify.toml` changes (see the `ignore` rule).

## Known limits
- The preflight finds live files by following references from `index.html` (and pages it loads).
  A file Netlify serves that nothing links to is invisible to it.
- Product photos in `emails/preview/*.html` are hotlinked from images.smol.com (smol's assets, not ours).

## Copy rules for the page (from portfolio research, 2026-12-12)
- Lead with the result and the business goal; hiring managers skim.
- Show decisions, not padded lists or counts of things built, but do name the platforms and disciplines (Brevo, Klaviyo, HTML email, segmentation, automation): job postings screen on them. No artefact counts as "results". (Updated 2026-12-21: the earlier "no skills and tools block" rule was dropped at the owner's request.)
- Do not brag about hygiene that is table stakes (mobile-first, alt text, UTMs, "zero broken images").
- Concept work stays labelled as concept work. Never imply client results.
- Fewer, deeper case studies beat many thin ones.
