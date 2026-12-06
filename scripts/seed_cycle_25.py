#!/usr/bin/env python3
"""Discovery cycle 25 (2026-12-06). Picks up cycle 24's open items. (OWNER'S PENDING DECISION,
IMPORTANT) 'Email Deliverability Specialist for 3 Companies' (id 72) rechecked per the task's
explicit instruction -- NO application package was prepared, that decision remains the owner's.
Still open: Interviewing still 0 (unchanged), invites sent/unanswered still 1/0 (unchanged), no
job-specific Hires field has ever appeared, client account essentially unchanged ($2.6K spent,
flat; 9 hires/5 active flat; hours flat at 85). Last viewed by client moved from cycle 24's "last
week" to "2 weeks ago" -- the same aging/staleness pattern as last cycle, not a fresh look. Now the
9TH consecutive cycle (17-25) it has sat with the owner, unresolved either way, not gone, not
filled. (a) Newsletter Specialist for Campaigns / Brevo (id 31) rechecked once more -- still open,
hourly rate STILL does not render (20TH consecutive cycle), no job-specific Hires field has ever
appeared. Interviewing unchanged at 2, invites 0/0. Last viewed moved from "last week" to "2 weeks
ago" (same aging pattern). Client account's total spend held FLAT again at $78K (hires flat at 36,
active flat at 15, hours rose slightly 2,092->2,097) -- a third consecutive cycle with no further
account-level movement. (b) Brevo CRM and Email Setup (id 40) rechecked directly -- Interviewing
STILL at 4, now a 14TH consecutive cycle (12-25) with no further climb. Invites-sent/unanswered
unchanged at 2/0. Rate confirmed still $10-28/hr. Last viewed by client moved from "2 weeks ago" to
"3 weeks ago" (same aging pattern, not fresh). Client account figures essentially flat again ($298
total spent, 2 hires/1 active unchanged; hours held flat at 25). Tier not revised. (c) Reddit
r/forhire: direct firecrawl_scrape attempted again (no paid scrapecreators Alexandria provider used
without the owner's go-ahead, open since cycle 7) -- failed identically ('not currently supported'),
the 20TH consecutive cycle blocked on the free method. (d) PeoplePerHour page 1 re-check
(direct-marketers category holding id 71) -- proposals still 26 (metadata-confirmed, unchanged),
the same three unanswered clarification-board questions persist (18 Nov, two from 16 Nov) with no
client response and no new question. The Email Marketing category page (page 1) was also read
directly this cycle -- several new-to-page listings appeared (cold-outbound lead-gen/B2B list-
building roles, a UK football-gaming user-acquisition gig, a Cold Email Marketing Specialist role
requiring 1,000 cold emails/day) but all are cold-outbound lead-generation/sales work outside scope
on tooling and category grounds, not managed-ESP campaign work -- none logged. (e) Contra (IMPORTANT
site-structure follow-up from cycle 24): the category-page workaround
('/featured-jobs/freelance-marketing-jobs') still renders real job cards directly without a login
wall. The only email-marketing-adjacent card is still 'Email Marketing Specialist - Dual Campaigns
for Parents & School Leaders' (already on file, id 19). No new Contra lead this cycle -- 25TH
consecutive cycle with no new actionable lead. The German-market direct search (25th consecutive
cycle -- still zero actionable client postings, only Brevo-tool/Fiverr-gig/directory pages, an old
cached Reddit thread, and YouTube tutorials) was also checked again. (f) freelance.de: re-checked
via the same working URL re-derived last cycle
(freelance.de/projekte/Marketing-Vertrieb-Kommunikation-Projekte, still 200 OK, now 124 projects).
First page of 25 reviewed directly again: still all SAP/CRM-Dynamics/sales-manager/product-
manager/technical-writer/temp-staffing roles -- zero email-marketing-platform postings. 19TH
consecutive cycle confirmed, via the same reusable working URL. (g) Useme.com: re-checked via the
same working category URL re-derived last cycle
(useme.com/en/jobs/category/marketing,37/email-marketing,116/, still 200 OK) -- every listed job
still shows status 'Finished', matching the finding from cycle 16 onward. No live Useme.com
email-marketing listing. Guru.com rechecked directly and is UNCHANGED: same 3 postings (Internet
Research & Outreach Assistant, still out of scope/data-entry work, now 94 quotes; 'Brevo CRM
Automation + B2B Cold Email' id 70 unchanged, 30 quotes; 'Email marketing' id 81 unchanged, 86
quotes). A generic-terms and Brevo-specific search surfaced THREE genuinely new-to-file Upwork
candidates this cycle, ALL REJECTED: (1) 'Email Marketing Operations Specialist -- List Cleanup,
Platform Migration & Deliverability' -- REJECTED, explicitly requires hands-on experience with
Omnisend, Klaviyo, or SendGrid (Omnisend and Klaviyo both PROHIBITED/unevidenced per the claims
register; SendGrid is also not evidenced -- only Brevo is), a repost with 50+ proposals already
(high competition), and the work itself (migrating a 20-year-old in-house system) does not overlap
the documented Brevo-specific skillset in any of the three required platforms; (2) 'Cold Email
Marketing Manager / Deliverability Expert' -- REJECTED, the role is ownership of an entire
cold-outbound sales operation (2,000 emails/day, domain rotation, warmup, A/B testing subject lines)
for a company that supplies leads and handles replies -- this is cold-infrastructure sales
execution, not managed-ESP campaign work, and the A/B-testing claim remains an unresolved CONFLICT
per the claims register that this role would require exercising; (3) 'Instantly.ai Expert / Email
Deliverability Specialist' -- REJECTED, explicitly requires being tested as an 'expert in
Instantly.ai' (PROHIBITED/unevidenced tool per the claims register) AND the listing's own Activity
panel already shows 'Hires: 1' (effectively filled), independent of the tooling mismatch. Two
Freelancer.com listings surfaced by search ('Upload HTML Email to Brevo', 118 proposals, and 'Brevo
and Hubspot Client Engagement Assistant - 15/07/2026', 10 proposals) were reviewed and NOT logged --
both are marked 'Closed' and were posted 5-7 months ago, i.e. stale/closed, not live candidates.
Checked and confirmed NOT newly logged (already on file by URL): the recurring set of Upwork and
Freelancer.com Brevo-search results from prior cycles. Direct business prospecting (master prompt
section 4.3/12) was not run this cycle, per the standing scope instruction. 0 new P0, 0 new P1 this
cycle; the owner's pending-decision candidate from cycles 17-24 remains unactioned per instruction,
now a 9th consecutive cycle. Appends to the same DB. Safe to re-run (INSERT OR IGNORE on url). See
reports/2026-12-06-discovery-cycle-25.md for the full narrative."""
import sqlite3
import pathlib
import datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "email_marketing_system.db"
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
CYCLE_TAG = "Cycle 25 (2026-12-06)"


def append_note_once(conn, url, addition):
    """Append addition to the opportunity's notes, unless this cycle's note is already there
    (idempotent against re-running this script)."""
    row = conn.execute("SELECT notes FROM opportunities WHERE url = ?", (url,)).fetchone()
    if not row:
        return
    existing = row[0] or ""
    if CYCLE_TAG in existing:
        return
    conn.execute(
        "UPDATE opportunities SET notes = ?, updated_at = ? WHERE url = ?",
        (existing + " | " + addition, NOW, url),
    )


def main():
    conn = sqlite3.connect(DB_PATH)

    upwork_id = conn.execute(
        "SELECT id FROM sources WHERE name = 'Upwork (public job pages via web search)'"
    ).fetchone()[0]

    opportunities = [
        dict(
            source_id=upwork_id,
            title="Email Marketing Operations Specialist — List Cleanup, Platform "
                  "Migration & Deliverability",
            client_name="U.S.-based client, Marco Island, member since Oct 27, 2010, Tech & IT, "
                        "mid-sized company (10-99 people)",
            url="https://www.upwork.com/freelance-jobs/apply/"
                "Email-Marketing-Operations-Specialist-List-Cleanup-Platform-Migration-"
                "Deliverability_~022128716363362882541/",
            posted_at="Repost of a previous listing (client restarting the review process after "
                      "receiving too many applications); last viewed by client 2 days ago",
            description="Audit and clean up multiple email lists (duplicates, invalid addresses, "
                        "bounces, unsubscribes, inactive contacts) built up over a 20-year-old "
                        "in-house system, recommend and migrate to a suitable ESP, establish "
                        "segmentation/sending schedules/list maintenance, and monitor "
                        "deliverability and sending reputation. Less than 30 hrs/week, 1-3 "
                        "months, Intermediate level, 50+ proposals, Interviewing 0, Invites "
                        "sent 0.",
            required_skills="Explicitly requires recent hands-on experience with Omnisend, "
                             "Klaviyo, or SendGrid (must explain which platforms the applicant "
                             "knows well) -- Omnisend and Klaviyo are both "
                             "PROHIBITED/unevidenced per the claims register, and SendGrid is "
                             "also not evidenced anywhere; only Brevo is. SPF/DKIM/DMARC "
                             "knowledge overlaps documented strengths, but the core "
                             "platform-migration requirement does not.",
            budget_amount=None, budget_currency="USD",
            budget_type="Hourly, rate not shown in public scrape",
            payment_platform="Upwork escrow (not independently tested for TRNC per "
                              "evidence/payment-routing.md)",
            client_history="Member since Oct 27, 2010; $428K total spent, 28 hires, 4 active, "
                            "27,823 hours logged -- a long-established, highly credible client "
                            "account.",
            verification_status="UNVERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Required-platform mismatch: the posting explicitly asks for "
                             "hands-on Omnisend, Klaviyo, or SendGrid experience, none of which "
                             "is evidenced (Omnisend and Klaviyo are PROHIBITED per the claims "
                             "register). This is a list-cleanup/platform-migration role scoped "
                             "around those three ESPs specifically, not Brevo, and it is also a "
                             "repost already drawing 50+ proposals -- high competition on top of "
                             "the tooling mismatch.",
            est_days_to_accessible_payment=None,
            score_probability_win=2, score_time_to_payment=10, score_skill_match=4,
            score_payment_certainty=8, score_compensation=5, score_client_credibility=9,
            score_repeat_potential=2, score_total=40,
            score_rationale="Client credibility is genuinely strong ($428K spent, 27,823 hours, "
                            "a long-tenured account) and the deliverability/list-hygiene "
                            "sub-skill overlaps documented strengths, but the role explicitly "
                            "requires hands-on Omnisend/Klaviyo/SendGrid experience -- none "
                            "evidenced, two PROHIBITED -- and competes against 50+ proposals "
                            "already. Rejected on required-tool mismatch, not scored up for the "
                            "credible client.",
            status="open",
            notes="New-to-file Upwork URL this cycle. Logged for completeness; not actionable "
                  "given the required-platform mismatch (Omnisend/Klaviyo/SendGrid, none "
                  "evidenced) and the high existing proposal count.",
        ),
        dict(
            source_id=upwork_id,
            title="Cold Email Marketing Manager / Deliverability Expert",
            client_name="U.S.-based software company, San Francisco, Education industry, "
                        "mid-sized company (10-99 people), member since Feb 3, 2025",
            url="https://www.upwork.com/freelance-jobs/apply/"
                "Cold-Email-Marketing-Manager-Deliverability-Expert_~022125349996963615486/",
            posted_at="Last viewed by client 3 days ago (fresh)",
            description="Own and run an entire cold-email outbound operation from scratch: "
                        "build/manage all cold email infrastructure (domains, mailboxes, "
                        "warmup, deliverability), send ~2,000 emails/day, A/B test subject "
                        "lines/copy/CTAs/send timing, recommend and manage the tools/platforms "
                        "used, and report weekly on performance. Client provides lead lists and "
                        "handles replies/sales conversations. $10-20/hr, Expert level, 6+ "
                        "months, Contract-to-hire, 20-50 proposals, Interviewing 0, Invites "
                        "sent 0.",
            required_skills="Deep cold-email infrastructure ownership (domain rotation, warmup "
                             "protocols, SPF/DKIM/DMARC, inbox placement) at volume, plus "
                             "explicit A/B testing of subject lines/copy/CTAs. The A/B-testing "
                             "claim is an unresolved CONFLICT per the claims register (DOC-2 "
                             "claims a 12% CTR result from A/B testing; the claim bank states "
                             "A/B testing has not been implemented) -- this role would require "
                             "exercising exactly that unresolved claim. The role is cold-outbound "
                             "sales-infrastructure ownership at scale, not managed-ESP campaign "
                             "work for an owned list.",
            budget_amount=15, budget_currency="USD",
            budget_type="Hourly, $10.00-$20.00",
            payment_platform="Upwork escrow (not independently tested for TRNC per "
                              "evidence/payment-routing.md)",
            client_history="Member since Feb 3, 2025; U.S.-based, Education industry, "
                            "mid-sized company; no total-spent figure shown pre-login on this "
                            "listing.",
            verification_status="UNVERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Scope mismatch: this is ownership of a high-volume cold-outbound "
                             "sales operation (2,000 emails/day, domain warmup/rotation at "
                             "scale), not managed-ESP campaign work on an owned list, and it "
                             "explicitly requires A/B testing -- a claim the evidence register "
                             "marks as an unresolved internal CONFLICT, not something that can "
                             "be honestly represented as demonstrated experience either way.",
            est_days_to_accessible_payment=None,
            score_probability_win=2, score_time_to_payment=10, score_skill_match=3,
            score_payment_certainty=6, score_compensation=4, score_client_credibility=4,
            score_repeat_potential=2, score_total=31,
            score_rationale="SPF/DKIM/DMARC knowledge is a genuine partial overlap, but the "
                            "role's core deliverable is cold-outbound sales infrastructure at "
                            "volume for a company that supplies the leads -- not managed-ESP "
                            "work -- and it explicitly requires A/B testing, a claim the "
                            "evidence register marks unresolved. Rejected on scope and the "
                            "unresolved-claim conflict, not scored up for the partial "
                            "deliverability overlap.",
            status="open",
            notes="New-to-file Upwork URL this cycle. Logged for completeness; not actionable "
                  "-- cold-outbound infrastructure ownership at volume, not managed-ESP "
                  "campaign work, and it would require relying on the unresolved A/B-testing "
                  "claim conflict.",
        ),
        dict(
            source_id=upwork_id,
            title="Instantly.ai Expert / Email Deliverability Specialist (Setup & Daily "
                  "Operations)",
            client_name="Australian medical device company (Pet CGM), Kings Park, member "
                        "since Sep 30, 2026",
            url="https://www.upwork.com/freelance-jobs/apply/"
                "Instantly-Expert-Email-Deliverability-Specialist-Setup-Daily-Operations_"
                "~022119750709013134102/",
            posted_at="Last viewed by client 4 weeks ago",
            description="Take over an existing paid Instantly.ai account to maximize inbox "
                        "placement, manage warmup, and set up/run campaigns against a verified "
                        "list of 500+ Australian veterinary clinics (copy already supplied). "
                        "Includes a scripted test question applicants must answer about fixing "
                        "Gmail spam-folder placement from inside Instantly.ai. Less than 30 "
                        "hrs/week, 1-3 months, Intermediate level, 20-50 proposals, Hires: 1, "
                        "Interviewing 6, Invites sent 4 (1 unanswered).",
            required_skills="Explicitly 'must be an expert in Instantly.ai' and will be tested "
                             "on it -- Instantly is PROHIBITED/unevidenced per the claims "
                             "register. No Brevo or other documented-platform overlap; the "
                             "deliverability-diagnosis knowledge (SPF/DKIM/DMARC, GlockApps/"
                             "Mail-Tester) is the only partial overlap.",
            budget_amount=10, budget_currency="USD",
            budget_type="Hourly, $10.00 (single rate shown, no stated upper bound)",
            payment_platform="Upwork escrow (not independently tested for TRNC per "
                              "evidence/payment-routing.md)",
            client_history="Member since Sep 30, 2026; AUS-based; $557 total spent, 18 hires, "
                            "10 active -- an active, engaged client account.",
            verification_status="UNVERIFIED",
            priority_tier="REJECTED",
            rejection_reason="The listing's own Activity panel already shows 'Hires: 1' -- this "
                             "job is effectively filled -- independent of the required-tool "
                             "problem: it explicitly requires being an expert in Instantly.ai "
                             "(PROHIBITED/unevidenced per the claims register) and says "
                             "applicants will be tested on it directly.",
            est_days_to_accessible_payment=None,
            score_probability_win=1, score_time_to_payment=8, score_skill_match=2,
            score_payment_certainty=6, score_compensation=4, score_client_credibility=6,
            score_repeat_potential=1, score_total=28,
            score_rationale="Client is credible and active, but the job already shows Hires=1 "
                            "(effectively closed) and explicitly requires tested Instantly.ai "
                            "expertise -- PROHIBITED/unevidenced. Rejected on both the "
                            "already-filled signal and the tooling requirement; not scored up "
                            "for client credibility.",
            status="open",
            notes="New-to-file Upwork URL this cycle. Logged for completeness; not actionable "
                  "-- already shows Hires: 1 (effectively filled), and separately requires "
                  "tested Instantly.ai expertise, a PROHIBITED/unevidenced tool.",
        ),
    ]

    for o in opportunities:
        o.update(discovered_at=NOW, updated_at=NOW)
        conn.execute("""INSERT OR IGNORE INTO opportunities
            (source_id, title, client_name, url, discovered_at, posted_at, description, required_skills,
             budget_amount, budget_currency, budget_type, payment_platform, client_history,
             verification_status, priority_tier, rejection_reason, est_days_to_accessible_payment,
             score_probability_win, score_time_to_payment, score_skill_match, score_payment_certainty,
             score_compensation, score_client_credibility, score_repeat_potential, score_total, score_rationale,
             status, notes, updated_at)
            VALUES (:source_id, :title, :client_name, :url, :discovered_at, :posted_at, :description, :required_skills,
             :budget_amount, :budget_currency, :budget_type, :payment_platform, :client_history,
             :verification_status, :priority_tier, :rejection_reason, :est_days_to_accessible_payment,
             :score_probability_win, :score_time_to_payment, :score_skill_match, :score_payment_certainty,
             :score_compensation, :score_client_credibility, :score_repeat_potential, :score_total, :score_rationale,
             :status, :notes, :updated_at)""", o)

    # Owner's pending-decision listing from cycles 17-24 -- rechecked, NOT actioned, per instruction.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Email-Deliverability-Specialist-for-Companies_~022118751105880279253/",
        CYCLE_TAG + " re-check per the task's explicit instruction: NO application package, "
        "draft, or proposal prepared -- that decision remains the owner's. Still open. "
        "Interviewing still 0 (unchanged). Invites sent/unanswered still 1/0 (unchanged). No "
        "job-specific Hires field has ever appeared. Last viewed by client moved from cycle 24's "
        "'last week' to '2 weeks ago' -- continued aging, not fresh activity. Client account "
        "essentially unchanged: $2.6K spent (flat), 9 hires/5 active flat; hours flat at 85. Now "
        "the 9th consecutive cycle (17-25) this decision has sat with the owner, with no closure "
        "signal either way -- not withdrawn, not filled.",
    )

    # Quiet re-check note on the still-open lead from cycles 5-24.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Newsletter-Specialist-for-Campaigns-Brevo_~022120509588989804149/",
        CYCLE_TAG + " quiet re-check (per owner's standing instruction, not re-flagged): still "
        "open. Hourly rate still does not render (20th consecutive cycle); no job-specific "
        "Hires field has ever appeared. Interviewing unchanged at 2, invites 0/0. Last viewed "
        "by client moved from 'last week' to '2 weeks ago' (continued aging). Client account's "
        "total spend held FLAT a third consecutive cycle at $78K (hires flat at 36, active flat "
        "at 15, hours rose slightly 2,092->2,097). Not gone, not closed, nothing job-specific "
        "to flag.",
    )

    # Re-check note on the PAYMENT_TIMELINE_UNCERTAIN "Brevo CRM and Email Setup" lead.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Brevo-CRM-and-Email-Setup_~022122535830947990577/",
        CYCLE_TAG + " re-check, with the listing's own Activity-on-this-job panel checked "
        "directly: no job-specific Hires field appears. Still open. Rate confirmed still "
        "$10-28/hr. Interviewing STILL at 4 -- now a 14TH consecutive cycle (12-25) with no "
        "further climb. Invites-sent/unanswered unchanged at 2/0. Last viewed by client moved "
        "from '2 weeks ago' to '3 weeks ago' (continued aging). Client account figures "
        "essentially flat again ($298 total spent, 2 hires/1 active unchanged; hours held flat "
        "at 25). Tier not revised.",
    )

    # PeoplePerHour id-71 recheck note.
    append_note_once(
        conn,
        "https://www.peopleperhour.com/freelance-jobs/marketing-branding-sales/direct-marketers/markerters-wanted-for-sale-of-products-email-campaigns-than-4531119",
        CYCLE_TAG + " re-check (page 1 only, per standing instruction): still listed, proposals "
        "still 26 (unchanged). The same three unanswered clarification-board questions persist "
        "(18 Nov, plus two from 16 Nov) with no client response; no new question appeared.",
    )

    # Contra's "Email Marketing Specialist - Dual Campaigns" card -- re-confirmed via the same
    # working category-page workaround found last cycle.
    append_note_once(
        conn,
        "https://contra.com/featured-jobs/freelance-marketing-jobs#email-marketing-specialist-dual-campaigns",
        CYCLE_TAG + ": the category-page workaround "
        "('/featured-jobs/freelance-marketing-jobs', found in cycle 24) still renders real job "
        "cards directly without login. This card is still listed there, confirmed by direct "
        "re-scrape; no status change.",
    )

    conn.execute("""INSERT INTO automation_runs
        (run_type, started_at, finished_at, sources_scanned, opportunities_found, opportunities_qualified, errors)
        VALUES (?,?,?,?,?,?,?)""",
        ("discovery_scan", NOW, NOW, 12, len(opportunities), 0,
         "Cycle 25. Followed up on all open items: owner's pending-decision listing ('Email "
         "Deliverability Specialist for 3 Companies', id 72) rechecked per explicit instruction "
         "-- NOT actioned, still open, still unfilled, now a 9th consecutive cycle (17-25) "
         "pending with the owner. (a) Newsletter Specialist for Campaigns / Brevo (id 31) "
         "rechecked once quietly -- still open, rate still unconfirmed (20th cycle), client "
         "account spend held flat a third consecutive cycle. (b) Brevo CRM and Email Setup "
         "(id 40) rechecked directly -- STILL stalled at Interviewing=4 for a 14TH consecutive "
         "cycle; client account essentially flat; tier not revised. (c) Reddit r/forhire: "
         "direct firecrawl_scrape attempted again -- blocked identically (20th consecutive "
         "cycle); paid scrapecreators provider deliberately NOT used again pending the owner's "
         "go-ahead from cycle 7. (d) PeoplePerHour page 1 re-checked -- id-71 unchanged (3 "
         "unanswered clarification questions persist, proposals flat at 26); the category page "
         "itself was read directly and surfaced only cold-outbound lead-gen/sales roles outside "
         "scope, none logged. (e) Contra re-checked via last cycle's working category-page "
         "workaround -- still renders without login, no new lead, 25th consecutive cycle. (f) "
         "freelance.de re-checked via last cycle's re-derived working URL -- still 200 OK, "
         "first page of 25 still all SAP/CRM/sales-manager/technical-writer roles, zero "
         "email-marketing-platform postings, 19th consecutive cycle. (g) Useme.com re-checked "
         "via last cycle's re-derived working URL -- still 200 OK, every listed job still "
         "'Finished'. Guru.com rechecked directly and is UNCHANGED (same 3 postings, now with "
         "higher quote counts). A generic-terms and Brevo-specific search found THREE "
         "genuinely new-to-file Upwork candidates, ALL REJECTED: (1) 'Email Marketing "
         "Operations Specialist -- List Cleanup, Platform Migration & Deliverability' -- "
         "REJECTED, requires Omnisend/Klaviyo/SendGrid (two PROHIBITED, none evidenced), 50+ "
         "proposals already; (2) 'Cold Email Marketing Manager / Deliverability Expert' -- "
         "REJECTED, cold-outbound sales-infrastructure ownership at 2,000 emails/day, not "
         "managed-ESP work, requires A/B testing (an unresolved claims-register CONFLICT); (3) "
         "'Instantly.ai Expert / Email Deliverability Specialist' -- REJECTED, explicitly "
         "requires tested Instantly.ai expertise (PROHIBITED) AND the listing's own Activity "
         "panel already shows Hires=1 (effectively filled). Two Freelancer.com listings found "
         "by search ('Upload HTML Email to Brevo', 'Brevo and Hubspot Client Engagement "
         "Assistant - 15/07/2026') were reviewed and NOT logged -- both marked 'Closed', posted "
         "5-7 months ago, stale. Direct business prospecting (master prompt section 4.3/12) "
         "was not run this cycle, per the standing scope instruction. 0 new P0, 0 new P1 this "
         "cycle; the owner's pending-decision candidate from cycles 17-24 remains unactioned "
         "per instruction, now a 9th consecutive cycle."))

    conn.commit()
    n = conn.execute("SELECT COUNT(*) FROM opportunities").fetchone()[0]
    print(f"Cycle 25 seeded. {n} total opportunities on file.")
    conn.close()


if __name__ == "__main__":
    main()
