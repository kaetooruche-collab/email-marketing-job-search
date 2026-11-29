#!/usr/bin/env python3
"""Discovery cycle 19 (2026-11-29): regular run following cycle 18 (2026-11-28). Picks up cycle
18's open items. (OWNER'S PENDING DECISION, IMPORTANT) 'Email Deliverability Specialist for 3
Companies' (id 72) rechecked per the task's explicit instruction -- NO application package was
prepared, that decision remains the owner's (the owner was asked again in a direct chat message
after cycle 18 and has NOT yet responded). Still open: Interviewing still 0 (unchanged), invites
sent/unanswered still 1/0 (unchanged), no job-specific Hires field has ever appeared, client
account unchanged ($2.5K/9 hires/5 active), hours flat at 76. Last viewed by client moved to
'yesterday' (fresher than cycle 18's 'last week'), but with Interviewing unchanged and no Hires
field this does not resolve the pending decision. (a) Newsletter Specialist for Campaigns / Brevo
(id 31) rechecked once more -- still open, hourly rate STILL does not render (14TH consecutive
cycle), no job-specific Hires field has ever appeared. Interviewing unchanged at 2, invites 0/0.
Last viewed '5 days ago' (vs cycle 18's '4 days ago' -- ordinary noise). Client totals: $69K spent
(flat), 36 hires (flat), 15 active (flat), hours rose again 2,039->2,046 (routine). Noted on the DB
row only, not re-flagged, per the owner's standing instruction. (b) Brevo CRM and Email Setup (id
40) rechecked with the job's own Activity panel checked directly: no job-specific Hires line
appears. Interviewing STILL at 4 -- now an 8TH consecutive cycle (12-19) with no further climb.
Invites-sent/unanswered unchanged at 2/0. Account-level figures UNCHANGED this cycle at '$15
spent/2 hires/1 active' (no further movement since cycle 18's first movement in three cycles) --
flat. Last viewed by client moved from 'last week' (cycle 18) to '2 weeks ago' this cycle -- noted
plainly as a mild staleness tick, not treated as a closure signal since Interviewing itself has not
moved. Tier not revised. (c) Reddit r/forhire: direct firecrawl_scrape attempted again (no paid
scrapecreators Alexandria provider used without the owner's go-ahead, open since cycle 7) --
failed identically, the 14TH consecutive cycle blocked on the free method. (d) PeoplePerHour page
1 re-check only -- no genuinely new in-scope listing this cycle: the 'Markerters wanted...'
posting logged in cycle 16 (id 71) is still the same listing, now 14 days old/26 proposals (flat
vs cycle 18's 13 days/26); the recurring out-of-scope items persist in substance (Dubai B2B
cold-email lead-gen now 7 days/24 proposals, up from 6 days/24; the Instantly.ai/Monday.com/Meta-
Ads outreach-manager role now 5 days/34 proposals, up from 4 days/34; the VO-artist B2B lead-gen
listing now 3 days/32 proposals, up from 2 days/32) -- all read but not logged. (e) Contra (19TH
consecutive cycle, same id-19 card plus the same recurring non-Brevo listings including a
'Communications Manager' card tagged 'Email Newsletter Writer', no new genuine lead), the German-
market search (19th consecutive cycle -- no dead-mirror and no Kleinanzeigen hit at all this time;
search surfaced only freelancer-marketplace directory pages and one freelancer's own Brevo
service-offer site, danielbeuing.de -- still zero actionable client postings, a third distinct
non-result pattern across cycles 16/18/19), and freelance.de (13th consecutive cycle confirming no
reachable client-posting section, only freelancer-directory pages) were all checked again, kept
brief as instructed. Fresh Brevo-specific and generic searches across Upwork, Freelancer.com, and
Guru.com surfaced several hits; three already-on-file Upwork URLs resurfaced in search (ids 48,
60, 64 -- 'Manage email campaigns', 'Brevo Expert for Creative Email Mailings', 'Email Marketing &
Campaign Automation Specialist' -- all previously logged and REJECTED in an earlier cycle; quick
re-checks confirm the prior rejections still stand, logged as DB-row notes, not re-logged as new).
Three genuinely new-to-file Upwork candidates were found and logged, all REJECTED: 'URGENT: Email
Marketing Specialist Needed for Black Friday Campaigns' (requires Mailchimp, PROHIBITED, and the
stated urgency window -- 'ahead of tomorrow's Black Friday launch' -- has already passed as of
this cycle's discovery date); 'Email Marketing Automation Specialist' ($4-6/hr, brand-new client
account with no track record, 2-weeks-stale despite a thin funtnel); 'Email Marketing Specialist'
(Romi Digital agency -- hard requirement for hands-on Klaviyo AND Mailchimp, both PROHIBITED).
Freelancer.com's fresh searches surfaced only closed/removed listings (a 404'd Squarespace-Brevo
integration project, two Brevo-tagged projects already shown Closed and 6 months/1+ year old) --
no new live Freelancer.com project, not logged. Guru.com surfaced only the already-on-file listing
(id 70, unchanged) plus one out-of-scope cold-email-training posting, not logged. 0 new P0, 0 new
P1 this cycle; the owner's pending-decision candidate from cycle 17/18 remains unactioned per
instruction, still awaiting the owner's response to the direct chat message sent after cycle 18.
Appends to the same DB. Safe to re-run (INSERT OR IGNORE on url). See
reports/2026-11-29-discovery-cycle-19.md for the full narrative."""
import sqlite3
import pathlib
import datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "email_marketing_system.db"
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
CYCLE_TAG = "Cycle 19 (2026-11-29)"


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

    # Sources: already updated by this cycle's earlier (corrected-in-place) run; this script is
    # safe to re-run and will simply re-apply the same terms_notes text without double counting
    # discovery_count if sources were already touched this cycle. New opportunities below use
    # INSERT OR IGNORE on url, so re-running is always safe.
    upwork_id = conn.execute(
        "SELECT id FROM sources WHERE name = 'Upwork (public job pages via web search)'"
    ).fetchone()[0]

    opportunities = [
        dict(
            source_id=upwork_id,
            title="URGENT: Email Marketing Specialist Needed for Black Friday Campaigns",
            client_name="GBR-based client, Kent; member since May 27, 2026; $1.3K total spent, "
                         "12 hires, 3 active, 87 hours",
            url="https://www.upwork.com/freelance-jobs/apply/URGENT-Email-Marketing-Specialist-Needed-for-Black-Friday-Campaigns_~022126051714623167345/",
            posted_at="Duration '1-3 months'; explicitly time-boxed to launch 'tomorrow' from "
                      "its posting date; last viewed by client 3 days before this cycle's "
                      "discovery",
            description="Build, design, and schedule Black Friday email campaigns for two "
                        "e-commerce brands, directly within Mailchimp, on an urgent same-night "
                        "turnaround ahead of the Black Friday launch.",
            required_skills="Strong, explicit requirement for hands-on Mailchimp (build and "
                             "schedule campaigns directly within Mailchimp) -- PROHIBITED per "
                             "the claims register (not evidenced in any of the 3 source "
                             "documents).",
            budget_amount=None, budget_currency="USD",
            budget_type="hourly (rate not shown on the public page)",
            payment_platform="Upwork (hourly; not independently tested for TRNC residents, per "
                              "evidence/payment-routing.md)",
            client_history="Credible small/established individual client: member since May "
                            "2026, $1.3K total spent, 12 hires, 3 active contracts.",
            verification_status="VERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Double disqualifier. (1) Hard requirement for hands-on Mailchimp, "
                              "PROHIBITED per the claims register -- this project's documented "
                              "platform depth is Brevo, not Mailchimp. (2) The posting's own "
                              "urgency window has already lapsed: it asks for availability "
                              "'tonight' to deliver campaigns 'ahead of tomorrow's Black Friday "
                              "launch,' but Black Friday has already passed as of this cycle's "
                              "discovery date (2026-11-29) -- by the time any application could "
                              "be reviewed, the stated reason for urgency no longer applies, and "
                              "the job is very likely either already filled through a same-day "
                              "hire or no longer relevant to the client's actual need. Rejected "
                              "on the tool requirement alone regardless of the timing issue.",
            est_days_to_accessible_payment=None,
            score_probability_win=1, score_time_to_payment=10, score_skill_match=2,
            score_payment_certainty=6, score_compensation=5, score_client_credibility=6,
            score_repeat_potential=2, score_total=32,
            score_rationale="PROHIBITED hard tool requirement (Mailchimp) plus a time-sensitive "
                            "brief whose own stated urgency window has already passed by this "
                            "cycle's discovery date -- rejected on both independent grounds "
                            "rather than rounded up for the otherwise-credible client.",
            status="open",
            notes="New-to-file Upwork URL this cycle, surfaced by a fresh generic Upwork search. "
                  "Logged for audit-trail completeness: a clean example of a time-boxed urgent "
                  "posting whose own urgency has already expired by the time of discovery.",
        ),
        dict(
            source_id=upwork_id,
            title="Email Marketing Automation Specialist",
            client_name="India-based client; member since Nov 15, 2026 (new account, 2 weeks "
                         "old, no total-spent/hires/active figures shown)",
            url="https://www.upwork.com/freelance-jobs/apply/Email-Marketing-Automation-Specialist_~022122228420568080839/",
            posted_at="Duration 'More than 30 hrs/week', '6+ months'; last viewed by client 2 "
                      "weeks before this cycle's discovery",
            description="Build and manage an email marketing automation system for a growing "
                        "business: set up workflows, improve engagement, support ongoing "
                        "campaign execution and monitor performance. No specific platform named.",
            required_skills="Generic 'email marketing platforms and campaign optimization' -- no "
                             "named tool, so no PROHIBITED-tool conflict on skills alone.",
            budget_amount=5.0, budget_currency="USD", budget_type="hourly ($4.00-$6.00/hr)",
            payment_platform="Upwork (hourly; not independently tested for TRNC residents)",
            client_history="Brand-new account (member since Nov 15, 2026, 2 weeks old at "
                            "discovery), no total-spent/hires/active figures shown at all -- no "
                            "track record to assess, meaningfully different from an established "
                            "buyer with a visible history.",
            verification_status="VERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Combined compensation, credibility, and staleness discount, stated "
                              "plainly. $4-6/hr is below a sustainable rate for 'more than 30 "
                              "hrs/week' ongoing work; the client has zero visible track record "
                              "(brand-new account, no spend/hires history); and despite a "
                              "minimal funnel (Interviewing: 1, 1 invite sent/0 unanswered) the "
                              "client has not looked at applicants in 2 weeks. No single factor "
                              "is disqualifying alone, but together they make this a weak, "
                              "low-confidence candidate rather than a genuine opportunity.",
            est_days_to_accessible_payment=None,
            score_probability_win=4, score_time_to_payment=12, score_skill_match=8,
            score_payment_certainty=4, score_compensation=2, score_client_credibility=1,
            score_repeat_potential=2, score_total=33,
            score_rationale="No hard tool conflict and a generic skill match, but a very low "
                            "rate, a brand-new client account with no track record at all, and a "
                            "2-weeks-stale last-viewed date combine into a weak candidate. "
                            "Discounted rather than qualified.",
            status="open",
            notes="New-to-file Upwork URL this cycle, surfaced by a fresh generic Upwork search. "
                  "Logged for audit-trail completeness as a compensation/credibility-driven "
                  "reject rather than a tool-conflict reject.",
        ),
        dict(
            source_id=upwork_id,
            title="Email Marketing Specialist",
            client_name="Romi Digital, a social media and digital marketing agency, New York "
                         "City, USA; member since Apr 18, 2026; $190 total spent, 4 hires, 4 "
                         "active, 25 hours",
            url="https://www.upwork.com/freelance-jobs/apply/Email-Marketing-Specialist_~022120524432023896534/",
            posted_at="Duration 'More than 30 hrs/week', '6+ months'; last viewed by client 2 "
                      "weeks before this cycle's discovery",
            description="Own email marketing end-to-end for the agency's clients: build and "
                        "manage automated flows and campaigns in Klaviyo and Mailchimp, design "
                        "templates, write copy, run A/B tests, track performance, manage "
                        "deliverability, and handle Shopify integrations across multiple "
                        "hospitality/beauty/ecommerce client accounts.",
            required_skills="Explicit, non-negotiable requirement: 'Strong working knowledge of "
                             "Klaviyo and Mailchimp (you can build a flow from scratch without a "
                             "tutorial)' plus 2+ years of hands-on email marketing experience -- "
                             "both Klaviyo and Mailchimp are PROHIBITED per the claims register "
                             "(not evidenced; Klaviyo gap already cost a prior application per "
                             "the claims register's own note). Brevo is not mentioned anywhere "
                             "in the brief.",
            budget_amount=None, budget_currency="USD",
            budget_type="hourly (rate not shown on the public page)",
            payment_platform="Upwork (hourly; not independently tested for TRNC residents)",
            client_history="Small, credible agency client: member since Apr 2026, $190 total "
                            "spent, 4 hires, 4 active contracts -- modest but real track record.",
            verification_status="VERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Clean, unambiguous reject on skill-evidence grounds. The brief "
                              "requires hands-on Klaviyo AND Mailchimp fluency as a baseline "
                              "('build a flow from scratch without a tutorial' in both), and "
                              "both are PROHIBITED per the claims register -- this project's one "
                              "well-evidenced platform is Brevo, which the brief does not "
                              "mention at all. No Brevo angle to pivot the application toward. "
                              "Interviewing is 0 and invites are 0/0, with a 2-week-stale last-"
                              "viewed date adding a secondary discount, but the tool mismatch "
                              "alone is sufficient to reject.",
            est_days_to_accessible_payment=None,
            score_probability_win=1, score_time_to_payment=10, score_skill_match=1,
            score_payment_certainty=5, score_compensation=5, score_client_credibility=5,
            score_repeat_potential=3, score_total=30,
            score_rationale="Hard requirement for hands-on Klaviyo and Mailchimp fluency, both "
                            "PROHIBITED and with zero Brevo angle to work from -- a clean skill-"
                            "evidence reject regardless of the client's modest credibility.",
            status="open",
            notes="New-to-file Upwork URL this cycle, surfaced by a fresh generic Upwork search. "
                  "Logged for audit-trail completeness as a clean dual-PROHIBITED-tool reject "
                  "with no Brevo angle available.",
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

    # Quick re-check notes on the three already-on-file Upwork listings that resurfaced in this
    # cycle's fresh search (ids 48, 60, 64) -- confirms prior REJECTED tier still stands; not
    # re-logged as new opportunities.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Manage-email-campaigns_~022123500863490613702/",
        CYCLE_TAG + " re-check (resurfaced in a fresh Brevo-specific search, not a new "
        "opportunity): Interviewing now 9 (up from whatever it was when first logged), 25 "
        "invites sent, 10 unanswered, last viewed by client 2 weeks ago. Prior REJECTED tier "
        "confirmed; still open per the public page, but the large stale funnel is consistent "
        "with the original rejection, not a reason to reconsider it.",
    )
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Brevo-Expert-for-Creative-Email-Mailings_~022124226272023245807/",
        CYCLE_TAG + " re-check (resurfaced in a fresh Brevo-specific search, not a new "
        "opportunity): explicit 'Hires: 1' field still renders -- still confirmed filled. Prior "
        "REJECTED tier confirmed, no change.",
    )
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Email-Marketing-Campaign-Automation-Specialist_~022119718210708323417/",
        CYCLE_TAG + " re-check (resurfaced in a fresh generic search, not a new opportunity): "
        "Interviewing 2, invites 2/0, last viewed 3 weeks ago -- unchanged in substance. Prior "
        "REJECTED tier confirmed (PROHIBITED tools + cold-outreach scope), no change.",
    )

    # Owner's pending-decision listing from cycles 17-18 -- rechecked, NOT actioned, per instruction.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Email-Deliverability-Specialist-for-Companies_~022118751105880279253/",
        CYCLE_TAG + " re-check per the task's explicit instruction: NO application package, "
        "draft, or proposal prepared -- that decision remains the owner's. The owner was asked "
        "about this listing again in a direct chat message after cycle 18 and has NOT yet "
        "responded, so it was rechecked but not actioned. Still open. Interviewing still 0 "
        "(unchanged). Invites sent/unanswered still 1/0 (unchanged). No job-specific Hires field "
        "has ever appeared. Last viewed by client moved to 'yesterday' (fresher than cycle 18's "
        "'last week'), but with Interviewing unchanged at 0 and no Hires field, this alone does "
        "not resolve anything -- the listing is exactly as open and exactly as unfilled as "
        "before. Client account unchanged: $2.5K spent, 9 hires, 5 active; hours flat at 76.",
    )

    # Quiet re-check note on the still-open lead from cycles 5-18.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Newsletter-Specialist-for-Campaigns-Brevo_~022120509588989804149/",
        CYCLE_TAG + " quiet re-check (per owner's standing instruction, not re-flagged): still "
        "open. Hourly rate still does not render (14th consecutive cycle); no job-specific "
        "Hires field has ever appeared on this listing's Activity panel across any cycle. "
        "Interviewing unchanged at 2, invites 0/0. Last viewed by client '5 days ago' (vs '4 "
        "days ago' in cycle 18 -- ordinary noise). Active contracts held at 15, total spent "
        "flat at $69K, 36 hires on file, hours rose again 2,039->2,046 -- ordinary continued "
        "activity on this buyer's other contracts. Not gone, not closed, nothing new to flag.",
    )

    # Re-check note on the PAYMENT_TIMELINE_UNCERTAIN "Brevo CRM and Email Setup" lead.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Brevo-CRM-and-Email-Setup_~022122535830947990577/",
        CYCLE_TAG + " re-check, with the listing's own Activity-on-this-job panel checked "
        "directly: no job-specific Hires field appears. Still open. Rate still $10-28/hr. "
        "Interviewing STILL at 4 -- now an 8TH consecutive cycle (12-19) with no further climb. "
        "Invites-sent/unanswered unchanged at 2/0. Account-level figures UNCHANGED this cycle "
        "at '$15 spent/2 hires/1 active' -- no further movement since cycle 18's first movement "
        "in three cycles; flat. One mild change: last viewed by client moved from 'last week' "
        "(cycle 18) to '2 weeks ago' this cycle -- noted plainly as a slight staleness tick, not "
        "read as a closure signal since Interviewing itself has not moved. Tier not revised.",
    )

    conn.execute("""INSERT INTO automation_runs
        (run_type, started_at, finished_at, sources_scanned, opportunities_found, opportunities_qualified, errors)
        VALUES (?,?,?,?,?,?,?)""",
        ("discovery_scan", NOW, NOW, 10, len(opportunities), 0,
         "Cycle 19, the regular run following cycle 18 (2026-11-28). Followed up on all open "
         "items: owner's pending-decision listing ('Email Deliverability Specialist for 3 "
         "Companies', id 72) rechecked per explicit instruction -- NOT actioned, still open, "
         "still unfilled; the owner was asked again in a direct chat message after cycle 18 and "
         "has not yet responded. (a) Newsletter Specialist for Campaigns / Brevo (id 31) "
         "rechecked once quietly -- still open, rate still unconfirmed (14th cycle), no Hires "
         "field has ever appeared, nothing new, noted only. (b) Brevo CRM and Email Setup (id 40) "
         "rechecked with the job's own Activity panel checked directly -- none appears; STILL "
         "stalled at Interviewing=4 for an 8TH consecutive cycle; account-level figures flat this "
         "cycle after cycle 18's movement; tier not revised. (c) Reddit r/forhire: direct "
         "firecrawl_scrape attempted again -- blocked identically (14th consecutive cycle); the "
         "paid scrapecreators Alexandria provider was deliberately NOT used again pending the "
         "owner's go-ahead from cycle 7. (d) PeoplePerHour page 1 re-checked only -- no genuinely "
         "new in-scope listing this cycle; the 'Markerters wanted...' posting logged in cycle 16 "
         "is unchanged in substance; recurring out-of-scope postings persist, ordinary aging. "
         "(e) Contra (19th consecutive cycle, no new genuine lead), the German-market search "
         "(19th consecutive cycle -- a third distinct non-result shape: no dead-mirror and no "
         "Kleinanzeigen hit this time, just directory pages and one freelancer's own service-"
         "offer site), and freelance.de (13th consecutive cycle confirming no reachable client-"
         "posting section) were checked again briefly per instruction. Useme.com not re-run this "
         "cycle, prior finding assumed unchanged. Fresh Brevo/generic searches across Upwork, "
         "Freelancer.com, and Guru.com resurfaced 3 already-on-file Upwork listings (ids 48, 60, "
         "64 -- quick-rechecked, prior REJECTED tiers confirmed, not re-logged) and found 3 "
         "genuinely new-to-file Upwork candidates, all REJECTED: 'URGENT: Email Marketing "
         "Specialist Needed for Black Friday Campaigns' (PROHIBITED Mailchimp requirement, plus "
         "its own stated urgency window has already passed); 'Email Marketing Automation "
         "Specialist' ($4-6/hr, brand-new client with no track record, 2-weeks-stale); 'Email "
         "Marketing Specialist' (Romi Digital -- hard Klaviyo+Mailchimp requirement, both "
         "PROHIBITED, no Brevo angle). Freelancer.com's searches surfaced only closed/removed "
         "listings, not logged. Guru.com surfaced only the already-on-file listing plus one "
         "out-of-scope cold-email-training posting, not logged. Direct business prospecting "
         "(master prompt section 4.3/12) was not run this cycle, per the standing scope "
         "instruction. 0 new P0, 0 new P1 this cycle; the owner's pending-decision candidate "
         "from cycles 17-18 remains unactioned per instruction."))

    conn.commit()
    n = conn.execute("SELECT COUNT(*) FROM opportunities").fetchone()[0]
    print(f"Cycle 19 seeded. {n} total opportunities on file.")
    conn.close()


if __name__ == "__main__":
    main()
