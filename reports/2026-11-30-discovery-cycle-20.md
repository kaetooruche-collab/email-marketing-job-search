# Discovery Cycle 20 — 2026-11-30

Regular run following cycle 19 (2026-11-29). Picks up cycle 19's open items and runs fresh
discovery searches.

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
  way (20th cycle running).
- A/B testing remains an unresolved CONFLICT — no listing this cycle directly tested it.
- TRNC payment-routing caveats from `evidence/payment-routing.md` apply to every new candidate
  scored this cycle; none independently tested for TRNC.

Checked `db/email_marketing_system.db` first — 78 opportunities on file from cycles 1–19, all
URLs cross-checked before logging anything new this cycle.

## Headline

**No new P0 or P1 this cycle, and the owner's pending decision from cycles 17–19 remains
genuinely live.** Per the task's explicit instruction, "Email Deliverability Specialist for 3
Companies" (Upwork, id 72) was rechecked **plainly, with no application package prepared** —
the listing is **still open, still unfilled**: Interviewing is still 0, the single invite is
still unanswered, no job-specific "Hires" field has appeared, and the client account is
unchanged ($2.5K spent, 9 hires, 5 active, 76 hours flat). The only change is "last viewed by
client" moving from "yesterday" (cycle 19) to "2 days ago" — noise, not a closure signal. Two
genuinely new Upwork candidates were found, scraped, and **both REJECTED**: one requires
Instantly (PROHIBITED) on top of an unusual "log into my computer" work arrangement; the other
requires hands-on experience with a specific WordPress-Brevo integration plugin ("AFI") and API
troubleshooting — developer work outside this project's documented Brevo marketing-platform
depth, at a $25 fixed price that is low for the effort implied. All of cycle 19's open items were
followed up on exactly as instructed. The Newsletter Specialist listing (id 31) remains flat
(15th cycle, rate never renders, no Hires field has ever appeared). The Brevo CRM and Email Setup
listing (id 40) is still stalled at Interviewing=4 for a **ninth** consecutive cycle.
PeoplePerHour page 1 produced no genuinely new in-scope listing; Reddit's free-method scrape
failed for a **15th** consecutive cycle. Contra (20 cycles), the German-market search (20
cycles), and freelance.de (14 cycles) were checked again and stay brief, consistent with recent
cycles — no actionable new result from any of the three.

## Cycle 19 follow-ups

### Owner's pending decision (IMPORTANT) — "Email Deliverability Specialist for 3 Companies" (Upwork, id 72)

Rechecked per the task's explicit instruction. **No application package, draft, or proposal has
been prepared.** This decision is the owner's, not mine, and stays exactly where cycle 19 left
it. Plain status update:

- **Still open.** Not closed, not withdrawn.
- **Interviewing: 0** — unchanged from cycle 19.
- **Invites sent: 1, unanswered: 0** — unchanged from cycle 19.
- **No job-specific "Hires" field appears** on this listing's Activity panel (only
  Proposals/Last viewed/Interviewing/Invites render) — consistent with every prior cycle.
- **Last viewed by client: "2 days ago"** — slightly less fresh than cycle 19's "yesterday," but
  with Interviewing still 0 and no Hires field, this says nothing about closure either way.
- **Client account unchanged**: $2.5K total spent, 9 hires, 5 active (same as cycle 19); hours
  logged flat at 76.
- Proposals still in the 20–50 band (unchanged).

**Bottom line: nothing about this cycle's check resolves the owner's pending decision one way or
the other.** It remains exactly as open and exactly as unfilled as it was in cycles 17–19.

### (a) Newsletter Specialist for Campaigns / Brevo (id 31) — flat again, nothing to flag

Rechecked once more as a quiet status check, per the owner's standing instruction. Current
state: **still open**. Hourly rate **still does not render** in the public scrape — the **15th
consecutive cycle** this has failed (the listing shows "Hourly" with no dollar range at all,
unlike every other hourly listing checked this cycle, which all show a rate band). No
job-specific "Hires" field has ever appeared on this listing's Activity panel, on this cycle's
scrape or any prior one on file. Interviewing unchanged at 2. Invites sent/unanswered unchanged
at 0/0. Last viewed by client "6 days ago" (vs "5 days ago" in cycle 19 — ordinary noise).
Account-level figures: $69K total spent (flat), 36 hires (flat), 15 active (flat), hours rose
again (2,046→2,058) — ongoing activity on this buyer's other contracts, nothing new. Noted on
the DB row and left at that, not retired and not re-flagged.

### (b) Brevo CRM and Email Setup (id 40) — ninth consecutive Interviewing stall

Rechecked with the listing's own Activity-on-this-job panel read directly. No job-specific
"Hires" line appears — only Proposals (20–50), Last viewed by client, Interviewing, and Invites
sent render. Interviewing is **still at 4** — now the **ninth** consecutive cycle (12 through
20) at exactly 4, with no further climb. Invites-sent/unanswered unchanged at 2/0. Account-level
figures are **unchanged this cycle**: "$15 total spent, 2 hires, 1 active" — identical to cycle
19, no further movement since cycle 18's one-time movement. "Last viewed by client" held at "2
weeks ago" (same as cycle 19). Rate still $10.00–$28.00/hr, confirmed on this cycle's scrape.
Tier not revised (`PAYMENT_TIMELINE_UNCERTAIN`).

### (c) Reddit r/forhire — still blocked, no paid provider used

Per instruction, did **not** use the `scrapecreators` Alexandria provider again without the
owner's go-ahead (open since cycle 7). A direct `firecrawl_scrape` attempt against the subreddit
failed identically: *"Firecrawl can't scrape this site because it is currently not supported."*
This is the **15th consecutive cycle** this has failed via the free method. No cost incurred, no
new data gained, as expected. **Still awaiting the owner's decision** on whether the paid
`scrapecreators` route is worth adopting going forward.

### (d) PeoplePerHour page 1 — no genuinely new in-scope listing this cycle

Only page 1 checked, per the confirmed finding that `?page=` only paginates the closed archive.
The "Markerters wanted for sale of products email campaigns thank u" listing (id 71) is still
present and unchanged in substance: proposals flat at **26** (same count as cycle 19's "14
days/26"), with the same two unanswered clarification-board questions from mid-November still
sitting unanswered. The recurring out-of-scope postings from prior cycles ("Cold Email Marketing
Specialist," the Dubai B2B tax-consultancy cold-outreach role, and the VO-artist B2B lead-gen
listing) continue to age in the feed (now 8 days/24 proposals and 4 days/32 proposals
respectively, both up by a day from cycle 19, ordinary movement); the Instantly.ai/Monday.com/
Meta-Ads outreach-manager role from cycle 19 no longer appears on page 1 at all (likely aged off
or closed — not independently verified, and out of scope either way since it required PROHIBITED
tools). Two new page-1 listings this cycle ("Help SwingSetStuff Locate Dealers" — wholesale
dealer lead generation, not email-marketing-platform work; "Find 75 Property Owners for Free
Listings" — sign-up-form lead generation, no email-marketing component) were read but not
logged: neither is in scope. None of the above were logged as new opportunities.

### (e) Contra (20 cycles), German-market search (20 cycles), and freelance.de (14 cycles)

All three were checked again this cycle, kept brief as instructed. Contra's featured-jobs page
rendered the **identical set of cards** as cycle 19 — the same "Email Marketing Specialist – Dual
Campaigns for Parents & School Leaders" card already on file (id 19, $25–40/hr), the same two
recurring non-Brevo listings ("Marketing Assistant for Launch Campaign," "Prepping Digital Assets
Before Launching Campaigns"), and the same "Communications Manager" card tagged "Email Newsletter
Writer" — all non-Brevo/non-platform work, no genuinely new client email-marketing posting. That
makes **20 consecutive cycles** for Contra with no new genuine email-marketing lead.

The German-market search this cycle again surfaced only freelancer-marketplace directory/profile
pages (freelance.de freelancer profiles listing Brevo as a skill, not client job postings) — no
dead mirror, no Kleinanzeigen hit, no directory noise of a materially different shape than cycle
19's. Net result unchanged: still **zero** actionable German-market email-marketing
opportunities, now the **20th** consecutive cycle.

freelance.de's dedicated query again surfaced only freelancer-directory/profile pages (several
individual freelancers listing Brevo among their skills) — no client project (Auftrag) posting.
**14 consecutive cycles** confirming no reachable client-posting section for this platform via
search.

**Useme.com** was not re-run this cycle; cycle 16's finding (every listing on the English page 1
"Finished") is assumed unchanged, consistent with lower-priority sources not needing a fresh
scrape every single cycle once a stable state is confirmed.

## P0 (0–7 day payment) — none found

## P1 (8–30 day payment) — none new this cycle. Carryover from cycles 5–20 unchanged:
"Email Deliverability Specialist for 3 Companies" (id 72), rechecked above — still open, still
awaiting the owner's decision, not actioned.

## New candidates checked this cycle (2 logged, both REJECTED)

| Opportunity | Source | Client | Outcome |
|---|---|---|---|
| Professional campaign - Brevo and Instantly | Upwork | US individual, member since 2012 ($14K spent, 29 hires, 11 active) | **REJECTED** — requires Instantly (PROHIBITED); also requires remote desktop access to the client's own computer |
| WordPress & Brevo Email Automation Integration – Troubleshooting & Setup | Upwork | Australia-based client ($8.6K spent, 107 hires, 13 active) | **REJECTED** — requires hands-on AFI-plugin/API-troubleshooting experience, not evidenced; developer work, not email-marketing-platform work; $25 fixed for an "urgent" troubleshooting job |

### Why "Professional campaign - Brevo and Instantly" was rejected

The brief requires hands-on proficiency in **both** Brevo and Instantly — Instantly is PROHIBITED
per the claims register (not evidenced in any of the 3 source documents; this project's
documented tool depth is Brevo alone). Independently, the brief's work arrangement is itself a
flag worth recording: it requires the freelancer to "log into my computer and work alongside me
directly," explicitly states "I WILL NOT TRAIN," and is written in an unusually blunt,
high-pressure tone ("NO IF AND BUTS," "DO NOT APPLY unless..."). The client account itself is
long-standing and reasonably credible (member since 2012, $14K total spent, 29 hires, 11 active
contracts, 420 hours), so the reject here rests on the tool requirement, not client credibility —
but the remote-desktop-access ask and the "no training" framing are noted plainly as additional
reasons this would be a poor fit even setting the tool gap aside. Interviewing is 0, invites are
0/0, posting viewed by the client "yesterday" (fresh), 15–20 proposals.

### Why "WordPress & Brevo Email Automation Integration – Troubleshooting & Setup" was rejected

The brief asks for a specific, narrow technical skill set: troubleshooting a WordPress "AFI"
plugin's connection to a Brevo automation, debugging why the plugin isn't listing available
automations, and confirming the fix end-to-end. This is API/plugin-integration debugging work,
not the campaign strategy, deliverability, or list-hygiene work this project's Brevo experience
is documented in — the claims register's Brevo depth is marketing-side (segmentation, lifecycle
states, deliverability, UTM tracking), not developer-side WordPress plugin troubleshooting, and
no claim of hands-on AFI-plugin or API-debugging experience exists anywhere in the source
documents. Independently, the compensation is thin for what's described as an "urgent" fix
requiring confident, no-hand-holding troubleshooting: $25 fixed price. The client itself is
credible (member since 2021, $8.6K total spent, 107 hires, 13 active contracts), and
Interviewing/invites are both 0, posted November 26 (4 days old at discovery) with 20–50
proposals — but the skill mismatch is sufficient to reject on its own, with the low fixed price
as a secondary factor.

### Already-on-file listings checked and confirmed not double-logged

- **"Brevo and Hubspot Client Engagement Assistant" (Freelancer.com, a second, differently-dated
  posting URL from the same Indonesian client already on file as id 36)** — scraped directly:
  this second posting is explicitly marked **Closed**, posted 5 months ago, $2–8/hr, 10
  proposals. It is a *different*, older, already-closed posting from the same buyer, not the
  live id-36 listing. Not logged, no change to id 36's status.
- A handful of Freelancer.com, Guru.com, and PeoplePerHour URLs surfaced by this cycle's fresh
  searches (e.g. `brevo-email-sales-strategist-needed`, `upload-completed-emails-brevo-right`,
  `brevo-email-automation-expert-needed`, the Guru.com Brevo CRM Automation listing) all matched
  URLs already on file under earlier IDs (27, 61, 28, 70 respectively) — confirmed by URL match,
  not re-logged.

## Source coverage this cycle

- **Upwork**: re-scraped all three carried-over leads (the owner's pending-decision listing, and
  follow-ups (a) and (b)). Fresh Brevo-specific and generic searches surfaced 2 new-to-file URLs
  (both logged as REJECTED, see table above).
- **Freelancer.com**: fresh Brevo-specific search surfaced only URLs already on file, plus one
  closed/stale duplicate posting from an already-on-file client (checked, not logged).
- **Guru.com**: fresh Brevo-specific search surfaced only the listing already on file (id 70,
  unchanged) plus one out-of-scope cold-email-training posting (already noted in cycle 19). Not
  logged again. Kept on the source list for future cycles.
- **PeoplePerHour**: page 1 only, per cycles 6–19's finding — no genuinely new in-scope listing
  this cycle (see follow-up (d)).
- **Contra**: 20th consecutive cycle with the same structural limitation — the identical set of
  real featured-job cards renders, but none new and email-marketing-relevant (see follow-up (e)).
- **Reddit r/forhire**: see follow-up (c) — direct scrape still blocked at the subreddit level;
  paid provider not used this cycle per instruction.
- **German-market search**: re-ran the German-language query — 20th consecutive cycle with no
  live, actionable German-market opening; this cycle surfaced only freelancer-directory/profile
  pages, consistent with the directory-noise pattern seen in recent cycles.
- **freelance.de**: tried the dedicated query again aimed at a genuine client project/Auftrag
  posting. Surfaced only freelancer-directory/profile pages — 14th consecutive cycle confirming
  no reachable client-posting section for this platform via search.
- **Useme.com**: not re-run this cycle; cycle 16's finding assumed unchanged.
- **Indeed / health-wellness + Brevo search angle**: re-run this cycle as a dedicated search —
  surfaced only generic Indeed category pages and unrelated marketing-specialist listings with no
  Brevo-specific or email-marketing-platform client posting; no change from cycles 13–19's
  treatment of this angle as low-yield.
- **Direct business prospecting** (master prompt §4.3/§12): not run this cycle, out of scope for
  this automated run, per the task instruction.

## System health

- Sources touched: 9 (Upwork, Freelancer.com, Guru.com, PeoplePerHour, Contra, Reddit [blocked, no
  paid provider], German-market direct search, freelance.de, Indeed/health-wellness angle), plus
  Useme.com assumed unchanged from cycle 16. Direct business prospecting flagged as
  out-of-scope-this-cycle rather than touched.
- Opportunities found and logged as full rows: 2 new (0 collisions with the existing 78 on file,
  after confirming several resurfaced hits were already on file and correctly excluded from
  re-logging), both `REJECTED`. Database now holds 80 opportunities.
- The owner's pending-decision listing (id 72) and both carried-over tracked leads (ids 31, 40)
  were all re-checked and had notes appended: id 72 remains genuinely open with no closure signal;
  id 31 saw no change worth flagging beyond ordinary account-level activity (15th consecutive
  cycle of the hourly-rate-never-renders oddity); id 40's account-level figures held flat this
  cycle for a 9th consecutive cycle at Interviewing=4. No tier was revised on any of the three.
- No automation failures beyond the expected, already-tracked ones. Reddit's scrape restriction
  held on the free method for a 15th consecutive cycle; the paid-provider question from cycle 7
  remains open and unanswered, so it wasn't used again. Contra (20th), the German-market search
  (20th), and freelance.de (14th) each logged another consecutive cycle of the same structural
  limitations already established in prior cycles.
- This cycle's clearest lesson: the "Professional campaign - Brevo and Instantly" listing is a
  useful reminder that a PROHIBITED-tool reject and a work-arrangement red flag (remote desktop
  access to the client's own machine, "I WILL NOT TRAIN") can co-occur on an otherwise
  long-standing, credible Upwork account — credibility and suitability are independent checks,
  and this cycle's rejection correctly rested on the tool gap rather than being softened by the
  client's track record.

## Recommended next 3 actions

1. **Still awaiting the owner's decision from cycle 17**, now four cycles running without a
   response: "Email Deliverability Specialist for 3 Companies" (Upwork, id 72) remains open,
   unfilled, and well-matched. Nothing has changed that would make this decision moot. No
   application package has been prepared. Awaiting the owner's go-ahead.
2. **Still awaiting the owner's decision from cycle 7**: whether to adopt the `scrapecreators`
   Reddit provider. Not re-raised as urgent — just restating that this decision is still open,
   now at a 15th consecutive blocked cycle on the free method.
3. **No action needed** on the Newsletter Specialist listing beyond the notes already recorded.
   The Brevo CRM and Email Setup listing is now at a 9th consecutive cycle with Interviewing
   unmoved at 4 — worth another glance if it ever moves, but not urgent on its own. Separately,
   the owner's still-open call from cycle 11 on whether to keep checking Contra, the German-market
   search angle, and freelance.de each cycle (20, 20, and 14 consecutive cycles with nothing
   new/live and actionable) remains unchanged and unforced.
