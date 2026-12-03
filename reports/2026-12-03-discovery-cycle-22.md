# Discovery Cycle 22 — 2026-12-03 (consolidated)

**Consolidation note:** the daily discovery trigger fired for both 2026-12-02 and 2026-12-03
while the session was idle. Per instruction, this is run as a single cycle (cycle 22) reflecting
the market as of today (2026-12-03), rather than two separate cycles — following this project's
established practice for consolidating backlogs. Picks up cycle 21's open items.

Scope per the recurring discovery mandate: job-board/freelance-opportunity discovery only. No
outreach, proposals, or CVs were drafted; nothing was submitted or applied to; no one was
contacted. Discovery, verification, scoring, DB updates, and reporting only, per master prompt
§11.3.

Read first, per protocol: `evidence/claims-register.md` and `evidence/payment-routing.md`. Key
things carried into scoring this cycle, unchanged:
- Brevo remains the one platform with strong, consistent documented evidence (and specifically,
  deliverability/SPF/DKIM/DMARC/list-hygiene is the single strongest sub-area).
- Klaviyo, Make.com, Zapier, n8n, Mailchimp, HubSpot, Instantly, Lemlist, Apollo, Expandi,
  Meta-ads, GoHighLevel, and Omnisend remain PROHIBITED/unevidenced claims; checked the claims
  register for updates this cycle — none found.
- German proficiency remains an unresolved CONFLICT — no live posting this cycle tested it either
  way (22nd cycle running).
- A/B testing remains an unresolved CONFLICT — no listing this cycle directly tested it.
- TRNC payment-routing caveats from `evidence/payment-routing.md` apply to every new candidate
  scored this cycle; none independently tested for TRNC.
- Job-search filter: opportunities requiring more than ~2 years of experience are outside scope
  — directly relevant this cycle (see the "Senior Email Marketing Specialist" rejection below).

Checked `db/email_marketing_system.db` first — 81 opportunities on file from cycles 1–21, all
URLs cross-checked before logging anything new this cycle.

## Headline

**No new P0 or P1 this cycle, and the owner's pending decision remains genuinely live, with no
closure signal.** Per the task's explicit instruction, "Email Deliverability Specialist for 3
Companies" (Upwork, id 72) was rechecked **plainly, with no application package prepared** — the
listing is **still open, still unfilled**: Interviewing is still 0, the single invite is still
unanswered, no job-specific "Hires" field has appeared, and the client account is essentially
unchanged ($2.6K spent, flat; 9 hires, 5 active, both flat; 82 hours, up slightly from 78). "Last
viewed by client" moved from "3 days ago" (cycle 21) to "5 days ago" — if anything a little less
fresh, not a closure signal either way. This is now the **6th consecutive cycle (17–22)** this
decision has sat with the owner; it has not gone quiet, been filled, or otherwise become moot.
Four genuinely new-to-file candidates were found this cycle (two on Upwork, one on Freelancer.com,
plus a fourth also on Upwork), and **all four were REJECTED** — one for a skill mismatch (primarily
a social-media/video-editing role with Brevo as only a minor task), one on pure economics/timing
(a near-worthless fixed budget with a bidding window closing in about a day), one for a
scope/evidence mismatch (cold-email sending infrastructure, not managed-ESP deliverability work),
and one for exceeding this project's own experience-level filter (explicitly requires 3+ years,
against Kaeto's actual ~11 months). All of cycle 21's open items were followed up on exactly as
instructed. The Newsletter Specialist listing (id 31) remains flat on its own job metrics (17th
consecutive cycle the hourly rate fails to render; no Hires field has ever appeared), though the
client account's total spend rose again ($76K→$78K) — unrelated account-level activity, not a
signal on this specific job. The Brevo CRM and Email Setup listing (id 40) is now at an **11th**
consecutive cycle stalled at Interviewing=4; unlike cycle 21, the client account's own figures did
**not** move further this cycle (flat at $298 spent / 2 hires / 1 active / 24 hours) — the one
burst of account-level activity seen last cycle has not continued. PeoplePerHour page 1 (both the
direct-marketers category and the digital-marketing/email-marketing category) produced no
genuinely new in-scope listing; Reddit's free-method scrape failed for a **17th** consecutive
cycle. Contra (22 cycles), the German-market search (22 cycles), and freelance.de (16 cycles) were
checked again and stay brief, consistent with recent cycles — no actionable new result from any of
the three. Useme.com was actively re-checked this cycle (not skipped) and reconfirmed cycle 16's
"all Finished" finding directly, yet again.

## Cycle 21 follow-ups

### Owner's pending decision (IMPORTANT) — "Email Deliverability Specialist for 3 Companies" (Upwork, id 72)

Rechecked per the task's explicit instruction. **No application package, draft, or proposal has
been prepared.** This decision is the owner's, not mine, and stays exactly where cycle 21 left
it, with no change that would make it moot. Plain status update:

- **Still open.** Not closed, not withdrawn, not filled.
- **Interviewing: 0** — unchanged from cycle 21.
- **Invites sent: 1, unanswered: 0** — unchanged from cycle 21.
- **No job-specific "Hires" field appears** on this listing's Activity panel (only
  Proposals/Last viewed/Interviewing/Invites render) — consistent with every prior cycle.
- **Last viewed by client: "5 days ago"** — down in freshness from cycle 21's "3 days ago," but
  with Interviewing still 0 and no Hires field, this says nothing about closure either way.
- **Client account essentially unchanged**: $2.6K total spent (flat), 9 hires, 5 active (both
  flat), hours up slightly to 82 (from 78).
- Proposals still in the 20–50 band (unchanged).

**Bottom line: nothing about this cycle's check resolves the owner's pending decision one way or
the other.** It remains exactly as open and exactly as unfilled as it has been across cycles
17–22, with no indication the listing has quietly died or been filled off-platform. That would
have resolved this by making it moot — it did not happen this cycle either.

### (a) Newsletter Specialist for Campaigns / Brevo (id 31) — flat on its own metrics, client account moved again

Rechecked once more as a quiet status check, per the owner's standing instruction. Current
state: **still open**. Hourly rate **still does not render** in the public scrape — the **17th
consecutive cycle** this has failed. No job-specific "Hires" field has ever appeared on this
listing's Activity panel. Interviewing unchanged at 2. Invites sent/unanswered unchanged at 0/0.
Last viewed by client "last week" (unchanged from cycle 21). Worth flagging plainly even though
not job-specific: the client account's total spent rose again this cycle, from $76K to **$78K**
(hires held flat at 36, active held flat at 15, hours rose 2,072→2,081) — continued account-level
spend growth, but spread across this buyer's other contracts, not this job, since hires/active/
Interviewing on this specific listing didn't move. Noted on the DB row and left at that, not
retired and not re-flagged, per standing instruction.

### (b) Brevo CRM and Email Setup (id 40) — eleventh consecutive Interviewing stall, and this cycle the client account also went quiet again

Rechecked with the listing's own Activity-on-this-job panel read directly. No job-specific
"Hires" line appears — only Proposals (20–50), Last viewed by client, Interviewing, and Invites
sent render. Interviewing is **still at 4** — now the **11th** consecutive cycle (12 through 22)
at exactly 4, with no further climb. Invites-sent/unanswered unchanged at 2/0. Rate confirmed
still $10.00–$28.00/hr. "Last viewed by client" held at "2 weeks ago" (unchanged). Unlike cycle
21, where the client's account-level figures jumped ($15→$298 spent, 24 hours logged), **this
cycle those figures held completely flat** — still $298 total spent, 2 hires, 1 active, 24 hours
— the same numbers as cycle 21. The one burst of account-level activity seen last cycle has not
continued into this one. Tier not revised (`PAYMENT_TIMELINE_UNCERTAIN`).

### (c) Reddit r/forhire — still blocked, no paid provider used

Per instruction, did **not** use the `scrapecreators` Alexandria provider again without the
owner's go-ahead (open since cycle 7). A direct `firecrawl_scrape` attempt against the subreddit
failed identically: *"Firecrawl can't scrape this site because it is currently not supported."*
This is the **17th consecutive cycle** this has failed via the free method. No cost incurred, no
new data gained, as expected. **Still awaiting the owner's decision** on whether the paid
`scrapecreators` route is worth adopting going forward.

### (d) PeoplePerHour page 1 — no genuinely new in-scope listing this cycle

Checked both the job's own page (direct-marketers category, id 71) and the dedicated
digital-marketing/email-marketing category page 1, per the confirmed finding from prior cycles
that `?page=` only paginates the closed archive. On id 71 ("Markerters wanted for sale of
products email campaigns thank u"): proposals held in the mid-to-high 20s (ordinary noise), and
the same three unanswered clarification-board questions from prior cycles persist (18 Nov 2026,
plus two from 16 Nov) — still no client response to any of the three, and no new question
appeared since cycle 21. On the email-marketing category page: some listing turnover from
cycle 21's snapshot — a new "I need email addresses that are qualified from LinkedIn" posting
(B2B lead-generation/data research for a security-recruitment firm, not an email marketing
platform job), plus a WordPress deliverability-plugin fix, a MailChimp-specific newsletter
request, a street-food app email design request, and a premium-domain B2B outreach posting —
none of these require an email-marketing-platform match in scope (several explicitly require
different, unevidenced tools like MailChimp, or aren't email-marketing-platform work at all).
None of the above were logged as new opportunities.

### (e) Contra (22 cycles), German-market search (22 cycles), and freelance.de (16 cycles)

All three were checked again this cycle, kept brief as instructed. Contra's featured-jobs page
rendered the **identical set of cards** as cycles 19–21 — the same "Email Marketing Specialist –
Dual Campaigns for Parents & School Leaders" card already on file (id 19, $25–40/hr, unchanged),
the same recurring non-Brevo listings ("Marketing Assistant for Launch Campaign," "Prepping
Digital Assets Before Launching Campaigns," "Social Media Carousel Designer") — all non-Brevo/
non-platform work, no genuinely new client email-marketing posting. That makes **22 consecutive
cycles** for Contra with no new genuine email-marketing lead.

The German-market search this cycle again surfaced only Brevo-tool/Fiverr-gig pages and
freelancer-marketplace directory/profile pages — no dead mirror, no Kleinanzeigen hit, no live
German-market client posting. Net result unchanged: still **zero** actionable German-market
email-marketing opportunities, now the **22nd** consecutive cycle.

freelance.de's dedicated query again surfaced only a `freelance.de/Brevo-Freelancer` directory-
finder page (not a client project/Auftrag posting) — **16 consecutive cycles** confirming no
reachable client-posting section for this platform via search.

**Useme.com** was actively re-run this cycle (not assumed unchanged). The email-marketing
category page was re-scraped directly: every visible listing still carries a "Finished" status
badge (same pattern as cycle 16's original finding, now directly reconfirmed yet again) — no
open client listing, and none of the visible postings name Brevo specifically (MailerLite,
Edrone, GetResponse, Klaviyo, and Snov.io all appear instead).

**Guru.com** was also checked: its "Top Email Marketing Freelance Jobs" listing now shows one
new posting — "Internet Research & Outreach Assistant" (posted Nov 29, $1K–$2.5K fixed) — but
this is categorized under Administrative & Secretarial / Data Entry / Data Collection, genuinely
web-research and outreach-list-building work, not email-marketing-platform work. Out of scope,
not logged. Ids 70 ("Brevo CRM Automation + B2B Cold Email") and 81 ("Email marketing," 100K–
250K/month, rejected cycle 21) are both unchanged, confirmed by URL match.

## P0 (0–7 day payment) — none found

## P1 (8–30 day payment) — none new this cycle. Carryover from cycles 5–22 unchanged:
"Email Deliverability Specialist for 3 Companies" (id 72), rechecked above — still open, still
awaiting the owner's decision, not actioned.

## New candidates checked this cycle (4 logged, ALL REJECTED)

| Opportunity | Source | Client | Outcome |
|---|---|---|---|
| Content & Marketing Coordinator (Instagram Reels, Canva, Brevo, Squarespace) | Upwork | LILA Devotional Arts, United States | **REJECTED** — primarily social-media/video-editing role; organic social & video editing not evidenced; Brevo only a minor task; already Interviewing=10 |
| Email Marketing Account Setup & Professional Campaign Design (accounting business) | Freelancer.com | Accounting/bookkeeping outsourcing firm | **REJECTED** — sub-USD-150 fixed budget, 32 proposals in, bidding ends in ~1 day |
| Email Deliverability Specialist (cold-email infra, 700K list) | Upwork | Individual client, Hong Kong | **REJECTED** — real scope is cold-email sending infrastructure/IP warmup, not managed-ESP work; $100 budget vs. Interviewing=15 |
| Senior Email Marketing Specialist (newsletter portfolio, 3 hires) | Upwork | Individual/company client, United States | **REJECTED** — explicitly requires 3+ years of experience, exceeding this project's own ~2-year filter; 50+ proposals |

### Why each was rejected

**Content & Marketing Coordinator (Sacred Arts Nonprofit, Upwork, $8–15/hr).** The job description
is dominated by Instagram content-calendar management, short-form Reel editing (CapCut/Premiere),
and Canva carousel design, with Squarespace/Shopify page updates as a nice-to-have. Email work is
a single bullet: "send a monthly newsletter in Brevo, maintain automated sequences... reply to
trip inquiries." The must-have skills that dominate the role — Instagram account management for a
brand, short-form video editing — are explicitly **not** evidenced per the claims register
("organic social... none demonstrated, don't claim"). Even setting the skill gap aside, the
listing already shows Interviewing=10, Invites sent=11 (5 unanswered), and was last viewed
"yesterday" — a saturated, actively-managed listing. Logged for completeness, not actionable.

**Email Marketing Account Setup & Professional Campaign Design (Freelancer.com, Project ID
40838786).** This one is a genuinely good skill match on paper — the client explicitly accepts
Brevo as a platform choice, and the scope (SPF/DKIM/DMARC authentication plus branded campaign
design) sits in the single strongest documented sub-area. It is rejected purely on economics and
timing: the fixed budget is INR 1,500–12,500 (roughly USD 18–150) for real deliverability and
design work, 32 proposals are already placed, and the bidding window is explicitly "Ends in 1
day." There is no realistic path to winning this one even with a strong proposal.

**Email Deliverability Specialist (Upwork, Hong Kong client, $100 fixed, posted Nov 26).** Reading
past the title, the actual ask is cold-email sending infrastructure: warming up IP addresses and
domains the freelancer supplies, to push a 700,000-record B2B conference-prospecting list at up
to 50,000 sends/day by end of December. No ESP is named anywhere in the listing — this is
materially different from, and larger than, anything in the documented Brevo-based deliverability
experience, and closer in kind to the PROHIBITED cold-email-infrastructure tooling category
(Instantly/Apollo-style sending operations) than to managed-ESP list hygiene. The $100 fixed
budget against Interviewing=15/Invites=25 (6 unanswered) compounds the scope mismatch with a
clear pay mismatch.

**Senior Email Marketing Specialist (Upwork, needs to hire 3 freelancers, $2,500 fixed / $2–3.5K
range, posted Nov 30).** A large, credible, high-spending client ($166K total spent, 45 hires),
but the listing explicitly requires "3+ years of experience in email marketing or newsletter
management," managing campaigns from 100K+ contacts each across a portfolio of 7–10 newsletters,
plus monetization/sponsorship experience. This project's own stated job-search filter rules out
opportunities requiring more than roughly 2 years of experience, and Kaeto's actual documented
tenure is approximately 11 months (HIBARR, January 2026–present) at a single employer. 50+
proposals are already in. Rejected on experience-level mismatch against this project's own
criteria, independent of the client's credibility or the pay.

### Already-on-file listings checked and confirmed not double-logged

- **Guru.com's "Brevo CRM Automation + B2B Cold Email" (id 70)** and **"Email marketing" (id 81)**
  — both still present on the category listing, confirmed by URL match, not re-logged.
- **A Freelancer.com "Brevo and Hubspot Client Engagement Assistant" URL** dated "15/07/2026" in
  its own title — checked directly: this is a stale repost roughly 4.5 months old, matching the
  same underlying project pattern as already-on-file id 36 (same title, same client type); not a
  new listing, not logged.

## Source coverage this cycle

- **Upwork**: re-scraped all three carried-over leads (the owner's pending-decision listing, and
  follow-ups (a) and (b)). Fresh Brevo-specific and generic searches surfaced three new-to-file
  candidates this cycle (Content & Marketing Coordinator, Email Deliverability Specialist/cold-
  email infra, Senior Email Marketing Specialist — all logged, all REJECTED), plus URLs already
  on file (ids 2, 10, 40, 41, 60, 63, 65, 79, 80) — no further new-to-file Upwork candidates.
- **Freelancer.com**: fresh search surfaced one new-to-file candidate (Email Marketing Account
  Setup for an accounting business — logged, REJECTED) and one stale ~4.5-month-old repost
  matching already-logged id 36's pattern (not logged); URLs already on file (ids 18, 34, 43, 61)
  confirmed unchanged.
- **Guru.com**: fresh check of the "Top Email Marketing Freelance Jobs" listing (still 3 postings
  total) found one new posting that is out-of-scope data-entry/research work (not logged),
  confirmed ids 70 and 81 unchanged.
- **PeoplePerHour**: page 1 only (both the direct-marketers category holding id 71, and the
  dedicated email-marketing category) — no genuinely new in-scope listing this cycle (see
  follow-up (d)).
- **Contra**: 22nd consecutive cycle with the same structural limitation — the identical set of
  real featured-job cards renders, nothing new and email-marketing-relevant (see follow-up (e)).
- **Reddit r/forhire**: see follow-up (c) — direct scrape still blocked at the subreddit level;
  paid provider not used this cycle per instruction.
- **German-market search**: re-ran the German-language query — 22nd consecutive cycle with no
  live, actionable German-market opening; this cycle surfaced only Brevo-tool/Fiverr-gig pages and
  freelancer-directory/profile pages.
- **freelance.de**: tried the dedicated query again aimed at a genuine client project/Auftrag
  posting. Surfaced only a freelancer-finder directory page — 16th consecutive cycle confirming no
  reachable client-posting section for this platform via search.
- **Useme.com**: actively re-run this cycle (not assumed unchanged) — directly reconfirmed the
  "all Finished" finding first established in cycle 16, yet again.
- **Indeed / general search, health-wellness + Brevo angle**: re-run this cycle — surfaced only
  Brevo's own blog/feature/help pages, YouTube tutorials, a Reddit r/Emailmarketing discussion
  thread, and generic third-party review/listicle pages — no current, actionable, freelance
  client posting; consistent with cycles 13–21's low-yield treatment of this angle.
- **Direct business prospecting** (master prompt §4.3/§12): not run this cycle, out of scope for
  this automated run, per the task instruction.

## System health

- Sources touched: 9 (Upwork, Freelancer.com, Guru.com, PeoplePerHour, Contra, Reddit [blocked, no
  paid provider], German-market direct search, freelance.de, Indeed/health-wellness angle), plus
  Useme.com actively re-checked rather than assumed unchanged this cycle. Direct business
  prospecting flagged as out-of-scope-this-cycle rather than touched.
- Opportunities found and logged as full rows: 4 new (0 collisions with the existing 81 on file),
  all `REJECTED`. Database now holds 85 opportunities.
- The owner's pending-decision listing (id 72) and both carried-over tracked leads (ids 31, 40)
  were all re-checked and had notes appended: id 72 remains genuinely open with no closure
  signal across 6 consecutive cycles; id 31 saw no job-specific change (17th consecutive cycle of
  the hourly-rate-never-renders oddity) despite the client account's total spend rising again;
  id 40's Interviewing count held flat for an 11th consecutive cycle, and this cycle the client
  account itself also went quiet again after one cycle of movement. No tier was revised on any
  of the three.
- No automation failures beyond the expected, already-tracked ones. Reddit's scrape restriction
  held on the free method for a 17th consecutive cycle; the paid-provider question from cycle 7
  remains open and unanswered, so it wasn't used again. Contra (22nd), the German-market search
  (22nd), and freelance.de (16th) each logged another consecutive cycle of the same structural
  limitations already established in prior cycles.
- This cycle's clearest lesson: all four new candidates were real, currently-open listings with
  no fabrication risk, but each failed on a different axis — skill-evidence gap, pure economics/
  timing, scope mismatch against prohibited-tool boundaries, and an explicit experience-level
  floor that exceeds this project's own search criteria. None were rounded up to make the cycle
  look more productive; each rejection is independently sufficient on its own stated grounds.

## Recommended next 3 actions

1. **Still awaiting the owner's decision from cycle 17**, now six cycles running without a
   response: "Email Deliverability Specialist for 3 Companies" (Upwork, id 72) remains open,
   unfilled, and well-matched. Nothing has changed that would make this decision moot. No
   application package has been prepared. Awaiting the owner's go-ahead.
2. **Still awaiting the owner's decision from cycle 7**: whether to adopt the `scrapecreators`
   Reddit provider. Not re-raised as urgent — just restating that this decision is still open,
   now at a 17th consecutive blocked cycle on the free method.
3. **No action needed** on the Newsletter Specialist or Brevo CRM and Email Setup listings
   beyond the notes already recorded, though both are worth a glance if their Interviewing counts
   ever move. Separately, the owner's still-open call from cycle 11 on whether to keep checking
   Contra, the German-market search angle, and freelance.de each cycle (22, 22, and 16 consecutive
   cycles with nothing new/live and actionable) remains unchanged and unforced.
