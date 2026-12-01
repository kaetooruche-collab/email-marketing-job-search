#!/usr/bin/env python3
"""Discovery cycle 21 (2026-12-01): regular run following cycle 20 (2026-11-30). Picks up cycle
20's open items. (OWNER'S PENDING DECISION, IMPORTANT) 'Email Deliverability Specialist for 3
Companies' (id 72) rechecked per the task's explicit instruction -- NO application package was
prepared, that decision remains the owner's. Still open: Interviewing still 0 (unchanged),
invites sent/unanswered still 1/0 (unchanged), no job-specific Hires field has ever appeared,
client account essentially unchanged ($2.6K spent, up trivially from $2.5K; 9 hires/5 active
flat; hours up slightly 76->78). Last viewed by client moved to '3 days ago' (from cycle 20's '2
days ago'), but with Interviewing unchanged and no Hires field this does not resolve the pending
decision -- now the 5th consecutive cycle (17-21) it has sat with the owner. (a) Newsletter
Specialist for Campaigns / Brevo (id 31) rechecked once more -- still open, hourly rate STILL does
not render (16TH consecutive cycle), no job-specific Hires field has ever appeared. Interviewing
unchanged at 2, invites 0/0. Last viewed 'last week' (vs cycle 20's '6 days ago' -- ordinary
noise). Client account total spent jumped $69K->$76K this cycle (hires flat at 36, active flat at
15, hours rose 2,058->2,072) -- real account-level movement, but not tied to this specific job
(its own Interviewing/invites held flat). Noted on the DB row only, not re-flagged, per the
owner's standing instruction. (b) Brevo CRM and Email Setup (id 40) rechecked with the job's own
Activity panel checked directly: no job-specific Hires line appears. Interviewing STILL at 4 --
now a 10TH consecutive cycle (12-21) with no further climb. Invites-sent/unanswered unchanged at
2/0. Rate confirmed still $10-28/hr. Last viewed by client held at '2 weeks ago' (unchanged).
Client account figures DID move this cycle: '$298 total spent' and '24 hours' (up from '$15
total spent' with no hours reported in cycles 18-20), while hires (2) and active (1) held flat --
reads as genuine client activity on their one existing contract, not on this tracked listing. Tier
not revised. (c) Reddit r/forhire: direct firecrawl_scrape attempted again (no paid
scrapecreators Alexandria provider used without the owner's go-ahead, open since cycle 7) --
failed identically, the 16TH consecutive cycle blocked on the free method. (d) PeoplePerHour page
1 re-check only (direct-marketers category holding id 71, plus the dedicated email-marketing
category) -- no genuinely new in-scope listing this cycle: id 71 proposals rose 26->27
(ordinary), a THIRD unanswered clarification-board question appeared (18 Nov, a different asker),
still no client response to any of the three; recurring out-of-scope items persist on the
category page (wholesale dealer lead-gen, VO-artist B2B lead-gen, property-owner sign-up lead-gen,
Dubai cold-email lead-gen now 9 days/25 proposals, up one day/one proposal from cycle 20). (e)
Contra (21ST consecutive cycle, the IDENTICAL set of cards as cycles 19-20 plus Contra's own
generic hire-a-freelancer pages via a dedicated follow-up search, no new genuine lead), the
German-market search (21st consecutive cycle -- only Brevo-tool/Fiverr-gig pages and
freelancer-directory/profile pages, still zero actionable client postings), and freelance.de
(15th consecutive cycle confirming no reachable client-posting section, only one
freelancer-directory profile page and the platform's privacy policy) were all checked again, kept
brief as instructed. Useme.com was ACTIVELY re-run this cycle (not assumed unchanged like cycle
20) -- directly reconfirmed cycle 16's 'all Finished' finding. Indeed/health-wellness + Brevo
angle re-run -- surfaced only Brevo's own careers/partner-directory pages, a Brevo-VA
business-services page, and one old (2024-dated) Reddit thread -- no current actionable posting,
consistent with cycles 13-20's low-yield treatment. Fresh Brevo/generic searches across Upwork,
Freelancer.com, and Guru.com found ONE genuinely new-to-file candidate on Guru.com ('Email
marketing', 100K-250K emails/month, posted Nov 9), REJECTED for being too vague/thin to qualify
(no stated platform, no visible budget/proposals without paid Guru membership, and a volume ask
that implies dedicated ESP infrastructure the client says they want to avoid handling). Checked
and confirmed NOT new/not logged: Guru's own id-70 listing unchanged (posted Nov 21); a
Freelancer.com 'Brevo Advanced Automation Expert' URL matching already-on-file id 43 by exact
path; a Freelancer.com 'Email Marketing Specialist' project (40564363), explicitly Closed, 94
proposals, requiring an unrelated 'Sales Genie' tool; a Freelancer.com 'BeeHiiv Newsletter Setup
Expert' project, explicitly Closed, posted over 1 year ago; a Facebook group post advertising a
Brevo-specific remote role, which could not be verified (Facebook is not scrapable in this
environment and is not a tracked source). 0 new P0, 0 new P1 this cycle; the owner's
pending-decision candidate from cycles 17-20 remains unactioned per instruction. Appends to the
same DB. Safe to re-run (INSERT OR IGNORE on url). See
reports/2026-12-01-discovery-cycle-21.md for the full narrative."""
import sqlite3
import pathlib
import datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "email_marketing_system.db"
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
CYCLE_TAG = "Cycle 21 (2026-12-01)"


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

    guru_id = conn.execute(
        "SELECT id FROM sources WHERE name = 'Guru.com'"
    ).fetchone()[0]

    opportunities = [
        dict(
            source_id=guru_id,
            title="Email marketing (100K-250K emails/month, hands-off)",
            client_name="Chris H., United States; no visible transaction/hire history without a "
                         "paid Guru membership",
            url="https://www.guru.com/jobs/email-marketing/2121737",
            posted_at="Posted November 09, 2026 (22 days old at this cycle's discovery); "
                      "no budget band or proposal count visible without a paid Guru membership",
            description="\"I have 100,000-250,000 emails that need to go out monthly. I'm "
                         "looking to be hands off this with this project and not handle the "
                         "back end management here or setup and ongoing maintenance. Please "
                         "respond with experience and monthly cost to maintain this project.\" "
                         "No ESP/platform is named anywhere in the visible listing.",
            required_skills="None stated -- no platform named, so this cannot be checked "
                             "against the claims register's Brevo-only evidence one way or the "
                             "other. The implied requirement (hands-off ongoing management of "
                             "100K-250K emails/month) is well beyond what a single freelancer "
                             "normally runs without a dedicated ESP relationship.",
            budget_amount=None, budget_currency="USD",
            budget_type="not stated publicly (gated behind paid Guru membership)",
            payment_platform="Guru.com (SafePay escrow; not independently tested for TRNC "
                              "residents, per evidence/payment-routing.md)",
            client_history="Not visible without a paid Guru membership -- no verifiable spend, "
                            "hire count, or rating could be checked.",
            verification_status="UNVERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Too vague and thin to qualify: no platform named (cannot be "
                             "checked against Brevo-only evidence), no visible budget or "
                             "proposal count without paying for Guru membership, and the stated "
                             "volume (100K-250K emails/month, wanted 'hands off') implies "
                             "dedicated ESP infrastructure and ongoing deliverability management "
                             "that sits awkwardly with the client's own stated wish to avoid "
                             "handling setup/maintenance themselves -- a scope/expectations "
                             "mismatch worth flagging independently of the tool-evidence gap. "
                             "Logged for audit-trail completeness rather than silently dropped.",
            est_days_to_accessible_payment=None,
            score_probability_win=2, score_time_to_payment=15, score_skill_match=3,
            score_payment_certainty=3, score_compensation=2, score_client_credibility=2,
            score_repeat_potential=3, score_total=30,
            score_rationale="No stated platform, no visible budget/competition data without "
                            "paid membership, unverifiable client history, and a scope ask "
                            "(hands-off management of a quarter-million emails/month) that "
                            "implies infrastructure this project's documented experience does "
                            "not establish at that scale -- rejected on vagueness and "
                            "scope mismatch, not scored up for being theoretically new.",
            status="open",
            notes="New-to-file Guru.com URL this cycle, surfaced on Guru's own 'Top Email "
                  "Marketing Freelance Jobs' listing page (now showing 3 postings total, up "
                  "from the 1 already on file as id 70). Logged for completeness; not actionable "
                  "as written.",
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

    # Owner's pending-decision listing from cycles 17-20 -- rechecked, NOT actioned, per instruction.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Email-Deliverability-Specialist-for-Companies_~022118751105880279253/",
        CYCLE_TAG + " re-check per the task's explicit instruction: NO application package, "
        "draft, or proposal prepared -- that decision remains the owner's. Still open. "
        "Interviewing still 0 (unchanged). Invites sent/unanswered still 1/0 (unchanged). No "
        "job-specific Hires field has ever appeared. Last viewed by client moved to '3 days ago' "
        "(from cycle 20's '2 days ago') -- with Interviewing unchanged at 0 and no Hires field, "
        "this does not resolve anything. Client account essentially unchanged: $2.6K spent (was "
        "$2.5K, trivial), 9 hires/5 active flat; hours up slightly 76->78. Now the 5th "
        "consecutive cycle (17-21) this decision has sat with the owner.",
    )

    # Quiet re-check note on the still-open lead from cycles 5-20.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Newsletter-Specialist-for-Campaigns-Brevo_~022120509588989804149/",
        CYCLE_TAG + " quiet re-check (per owner's standing instruction, not re-flagged): still "
        "open. Hourly rate still does not render (16th consecutive cycle); no job-specific "
        "Hires field has ever appeared. Interviewing unchanged at 2, invites 0/0. Last viewed "
        "by client 'last week' (vs '6 days ago' in cycle 20 -- ordinary noise). Client account "
        "total spent jumped $69K->$76K this cycle (hires flat at 36, active flat at 15, hours "
        "rose 2,058->2,072) -- real account-level movement, but not tied to this specific job, "
        "whose own Interviewing/invites held flat. Not gone, not closed, nothing job-specific "
        "to flag.",
    )

    # Re-check note on the PAYMENT_TIMELINE_UNCERTAIN "Brevo CRM and Email Setup" lead.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Brevo-CRM-and-Email-Setup_~022122535830947990577/",
        CYCLE_TAG + " re-check, with the listing's own Activity-on-this-job panel checked "
        "directly: no job-specific Hires field appears. Still open. Rate confirmed still "
        "$10-28/hr. Interviewing STILL at 4 -- now a 10TH consecutive cycle (12-21) with no "
        "further climb. Invites-sent/unanswered unchanged at 2/0. Last viewed by client held at "
        "'2 weeks ago' (unchanged). Client account figures DID move this cycle: '$298 total "
        "spent' and '24 hours' (up from '$15 total spent' with no hours reported cycles 18-20), "
        "while hires (2) and active (1) held flat -- reads as genuine client activity on their "
        "existing contract, not on this tracked listing. Tier not revised.",
    )

    # PeoplePerHour id-71 recheck note.
    append_note_once(
        conn,
        "https://www.peopleperhour.com/freelance-jobs/marketing-branding-sales/direct-marketers/markerters-wanted-for-sale-of-products-email-campaigns-than-4531119",
        CYCLE_TAG + " re-check (page 1 only, per standing instruction): still listed, proposals "
        "rose 26->27 (ordinary). A THIRD unanswered clarification-board question appeared (18 "
        "Nov 2026, a different asker from the two mid-November ones) -- still no client response "
        "to any of the three. Not gone, not closed.",
    )

    conn.execute("""INSERT INTO automation_runs
        (run_type, started_at, finished_at, sources_scanned, opportunities_found, opportunities_qualified, errors)
        VALUES (?,?,?,?,?,?,?)""",
        ("discovery_scan", NOW, NOW, 10, len(opportunities), 0,
         "Cycle 21, the regular run following cycle 20 (2026-11-30). Followed up on all open "
         "items: owner's pending-decision listing ('Email Deliverability Specialist for 3 "
         "Companies', id 72) rechecked per explicit instruction -- NOT actioned, still open, "
         "still unfilled, now a 5th consecutive cycle (17-21) pending with the owner. (a) "
         "Newsletter Specialist for Campaigns / Brevo (id 31) rechecked once quietly -- still "
         "open, rate still unconfirmed (16th cycle), no Hires field has ever appeared on the "
         "job itself, though the client account's total spend jumped $69K->$76K (unrelated "
         "account-level activity). (b) Brevo CRM and Email Setup (id 40) rechecked with the "
         "job's own Activity panel checked directly -- none appears; STILL stalled at "
         "Interviewing=4 for a 10TH consecutive cycle; but the client account showed its first "
         "real movement since cycle 18 ($15->$298 spent, 24 hours logged) while hires/active "
         "held flat; tier not revised. (c) Reddit r/forhire: direct firecrawl_scrape attempted "
         "again -- blocked identically (16th consecutive cycle); the paid scrapecreators "
         "Alexandria provider was deliberately NOT used again pending the owner's go-ahead from "
         "cycle 7. (d) PeoplePerHour page 1 re-checked (direct-marketers category plus the "
         "dedicated email-marketing category) -- no genuinely new in-scope listing this cycle; "
         "id-71 proposals rose 26->27, a third unanswered clarification question appeared; "
         "recurring out-of-scope items persist on the category page, not logged. (e) Contra "
         "(21st consecutive cycle, identical cards plus Contra's own generic hire pages via a "
         "follow-up search, no new genuine lead), the German-market search (21st consecutive "
         "cycle -- only Brevo-tool/Fiverr-gig and directory pages, still zero actionable client "
         "postings), and freelance.de (15th consecutive cycle confirming no reachable "
         "client-posting section) were all checked again briefly per instruction. Useme.com "
         "was ACTIVELY re-run this cycle (not assumed unchanged) and directly reconfirmed cycle "
         "16's 'all Finished' finding. Indeed/health-wellness + Brevo angle re-run -- only "
         "Brevo's own corporate/partner pages and one stale 2024 Reddit thread, no actionable "
         "client posting, consistent with cycles 13-20's low-yield treatment. Fresh "
         "Brevo/generic searches across Upwork, Freelancer.com, and Guru.com found ONE "
         "genuinely new-to-file candidate on Guru.com ('Email marketing', 100K-250K "
         "emails/month), REJECTED for vagueness (no stated platform, no visible budget/"
         "proposals without paid membership, scope/expectations mismatch at that volume). "
         "Checked and confirmed not newly logged: Guru's own id-70 listing unchanged; a "
         "Freelancer.com URL matching already-on-file id 43 by exact path; two long-closed "
         "Freelancer.com projects (Sales Genie requirement; BeeHiiv, >1 year stale); one "
         "unverifiable Facebook group post (not scrapable, not a tracked source). Direct "
         "business prospecting (master prompt section 4.3/12) was not run this cycle, per the "
         "standing scope instruction. 0 new P0, 0 new P1 this cycle; the owner's "
         "pending-decision candidate from cycles 17-20 remains unactioned per instruction."))

    conn.commit()
    n = conn.execute("SELECT COUNT(*) FROM opportunities").fetchone()[0]
    print(f"Cycle 21 seeded. {n} total opportunities on file.")
    conn.close()


if __name__ == "__main__":
    main()
