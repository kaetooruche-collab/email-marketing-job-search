#!/usr/bin/env python3
"""Discovery cycle 20 (2026-11-30): regular run following cycle 19 (2026-11-29). Picks up cycle
19's open items. (OWNER'S PENDING DECISION, IMPORTANT) 'Email Deliverability Specialist for 3
Companies' (id 72) rechecked per the task's explicit instruction -- NO application package was
prepared, that decision remains the owner's. Still open: Interviewing still 0 (unchanged),
invites sent/unanswered still 1/0 (unchanged), no job-specific Hires field has ever appeared,
client account unchanged ($2.5K/9 hires/5 active), hours flat at 76. Last viewed by client moved
to '2 days ago' (from cycle 19's 'yesterday'), but with Interviewing unchanged and no Hires field
this does not resolve the pending decision. (a) Newsletter Specialist for Campaigns / Brevo (id
31) rechecked once more -- still open, hourly rate STILL does not render (15TH consecutive
cycle), no job-specific Hires field has ever appeared. Interviewing unchanged at 2, invites 0/0.
Last viewed '6 days ago' (vs cycle 19's '5 days ago' -- ordinary noise). Client totals: $69K spent
(flat), 36 hires (flat), 15 active (flat), hours rose again 2,046->2,058 (routine). Noted on the
DB row only, not re-flagged, per the owner's standing instruction. (b) Brevo CRM and Email Setup
(id 40) rechecked with the job's own Activity panel checked directly: no job-specific Hires line
appears. Interviewing STILL at 4 -- now a 9TH consecutive cycle (12-20) with no further climb.
Invites-sent/unanswered unchanged at 2/0. Account-level figures UNCHANGED this cycle at '$15
spent/2 hires/1 active' (no further movement) -- flat. Last viewed by client held at '2 weeks
ago' (same as cycle 19). Rate confirmed still $10-28/hr. Tier not revised. (c) Reddit r/forhire:
direct firecrawl_scrape attempted again (no paid scrapecreators Alexandria provider used without
the owner's go-ahead, open since cycle 7) -- failed identically, the 15TH consecutive cycle
blocked on the free method. (d) PeoplePerHour page 1 re-check only -- no genuinely new in-scope
listing this cycle: the 'Markerters wanted...' posting (id 71) unchanged in substance, proposals
flat at 26 (same as cycle 19); recurring out-of-scope items persist (Dubai B2B cold-email lead-gen
now 8 days/24 proposals, up from 7 days/24; the VO-artist B2B lead-gen listing now 4 days/32
proposals, up from 3 days/32); the Instantly.ai/Monday.com/Meta-Ads outreach-manager role no
longer appears on page 1 (aged off or closed, not independently verified, out of scope either
way). Two new page-1 listings read but not logged as out of scope (wholesale dealer lead-gen,
property-owner sign-up lead-gen -- neither is email-marketing-platform work). (e) Contra (20TH
consecutive cycle, the IDENTICAL set of cards as cycle 19 -- same id-19 card plus the same
recurring non-Brevo listings including the 'Communications Manager'/'Email Newsletter Writer'
card, no new genuine lead), the German-market search (20th consecutive cycle -- only
freelancer-directory/profile pages, no dead-mirror, no Kleinanzeigen hit, still zero actionable
client postings), and freelance.de (14th consecutive cycle confirming no reachable
client-posting section, only freelancer-directory/profile pages) were all checked again, kept
brief as instructed. Fresh Brevo-specific and generic searches across Upwork, Freelancer.com, and
Guru.com surfaced two genuinely new-to-file Upwork candidates, both REJECTED: 'Professional
campaign - Brevo and Instantly' (requires Instantly, PROHIBITED, plus an unusual requirement to
log into the client's own computer and a 'I WILL NOT TRAIN' framing); 'WordPress & Brevo Email
Automation Integration -- Troubleshooting & Setup' (requires hands-on AFI-plugin/API-
troubleshooting experience, not evidenced -- developer work, not documented marketing-platform
work -- at a thin $25 fixed price for an urgent fix). A second, differently-dated, already-CLOSED
Freelancer.com posting from the same Indonesian client already on file as id 36 ('Brevo and
Hubspot Client Engagement Assistant') was scraped directly and confirmed closed/stale, not
logged, no change to id 36. Several other resurfaced Freelancer.com/Guru.com URLs matched
already-on-file IDs (27, 61, 28, 70) by exact URL, confirmed not re-logged. 0 new P0, 0 new P1
this cycle; the owner's pending-decision candidate from cycles 17-19 remains unactioned per
instruction. Appends to the same DB. Safe to re-run (INSERT OR IGNORE on url). See
reports/2026-11-30-discovery-cycle-20.md for the full narrative."""
import sqlite3
import pathlib
import datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "email_marketing_system.db"
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
CYCLE_TAG = "Cycle 20 (2026-11-30)"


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
            title="Professional campaign - Brevo and Instantly",
            client_name="US-based individual client, Elberta; member since Oct 21, 2012; $14K "
                         "total spent, 29 hires, 11 active, 420 hours",
            url="https://www.upwork.com/freelance-jobs/apply/Professional-campaign-Brevo-and-Instantly_~022127152662605091709/",
            posted_at="More than 30 hrs/week, 1-3 months, Expert level, contract-to-hire; last "
                      "viewed by client yesterday",
            description="Create, manage, and execute campaigns using both Brevo and Instantly. "
                        "Explicitly requires logging into the client's own computer to work "
                        "alongside them directly; states 'I WILL NOT TRAIN.'",
            required_skills="Hands-on proficiency in BOTH Brevo and Instantly required -- "
                             "Instantly is PROHIBITED per the claims register (not evidenced in "
                             "any of the 3 source documents; this project's documented tool "
                             "depth is Brevo alone).",
            budget_amount=None, budget_currency="USD",
            budget_type="hourly (rate not shown on the public page)",
            payment_platform="Upwork (hourly; not independently tested for TRNC residents, per "
                              "evidence/payment-routing.md)",
            client_history="Long-standing, credible individual client: member since 2012, $14K "
                            "total spent, 29 hires, 11 active contracts, 420 hours logged.",
            verification_status="VERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Hard requirement for hands-on Instantly, PROHIBITED per the claims "
                              "register -- this project's one well-evidenced platform is Brevo, "
                              "not Instantly. Independently, the brief's work arrangement is a "
                              "secondary flag worth recording: it requires remote-desktop access "
                              "to the client's own computer, states 'I WILL NOT TRAIN,' and is "
                              "written in an unusually blunt, high-pressure tone. The client's "
                              "own track record is reasonably credible, so the reject rests on "
                              "the tool gap, not on client credibility.",
            est_days_to_accessible_payment=None,
            score_probability_win=2, score_time_to_payment=10, score_skill_match=3,
            score_payment_certainty=6, score_compensation=5, score_client_credibility=6,
            score_repeat_potential=2, score_total=34,
            score_rationale="PROHIBITED hard tool requirement (Instantly) on top of an unusual "
                            "remote-desktop-access work arrangement and a 'no training' "
                            "framing -- rejected on the tool gap, with the work-arrangement flag "
                            "noted as an independent reason this would be a poor fit regardless.",
            status="open",
            notes="New-to-file Upwork URL this cycle, surfaced by a fresh Brevo-specific search. "
                  "Logged for audit-trail completeness: a credible, long-standing client "
                  "account paired with a dual-PROHIBITED/unusual-arrangement reject.",
        ),
        dict(
            source_id=upwork_id,
            title="WordPress & Brevo Email Automation Integration – Troubleshooting & Setup",
            client_name="Australia-based client, Ashmroe; member since Aug 18, 2021; $8.6K "
                         "total spent, 107 hires, 13 active, 6 hours",
            url="https://www.upwork.com/freelance-jobs/apply/WordPress-Brevo-Email-Automation-Integration-Troubleshooting-Setup_~022125879435924480234/",
            posted_at="$25.00 fixed price, posted November 26, 2026 (4 days old at this cycle's "
                      "discovery); one-time project, no 'last viewed by client' field rendered "
                      "on this listing",
            description="Troubleshoot an existing Brevo email automation's connection to "
                        "WordPress via the 'AFI' plugin, which is not displaying available "
                        "automations/lists for selection; get the integration working and test "
                        "it end-to-end. Explicitly urgent, no training/learning-as-you-go "
                        "accepted.",
            required_skills="Hands-on experience with the WordPress 'AFI' plugin specifically, "
                             "plus API/plugin-connection troubleshooting -- not evidenced "
                             "anywhere in the claims register. This is developer-side "
                             "integration debugging, not the marketing-side Brevo depth "
                             "(segmentation, deliverability, lifecycle states, UTM tracking) "
                             "this project's experience is documented in.",
            budget_amount=25.0, budget_currency="USD", budget_type="fixed ($25.00)",
            payment_platform="Upwork (fixed price; not independently tested for TRNC residents)",
            client_history="Established, credible client: member since 2021, $8.6K total spent, "
                            "107 hires, 13 active contracts.",
            verification_status="VERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Skill-evidence reject: requires hands-on experience with a "
                              "specific WordPress-Brevo integration plugin and API/plugin "
                              "troubleshooting, neither of which is evidenced in the claims "
                              "register -- this is developer-side debugging work, not the "
                              "documented marketing-side Brevo depth this project can credibly "
                              "claim. Secondary factor: $25 fixed price is thin for an 'urgent' "
                              "troubleshooting job with no training expected.",
            est_days_to_accessible_payment=None,
            score_probability_win=2, score_time_to_payment=20, score_skill_match=2,
            score_payment_certainty=8, score_compensation=2, score_client_credibility=8,
            score_repeat_potential=1, score_total=43,
            score_rationale="A credible client and fast theoretical payment horizon (small fixed "
                            "price, one-time project) are outweighed by a clean skill mismatch: "
                            "no evidenced AFI-plugin or API-troubleshooting experience, and a "
                            "thin $25 fixed price for urgent debugging work -- rejected on the "
                            "skill gap, not rounded up for the fast nominal payment horizon.",
            status="open",
            notes="New-to-file Upwork URL this cycle, surfaced by a fresh Brevo-specific search. "
                  "Logged as a clean example of developer-side integration work being "
                  "mis-adjacent to this project's marketing-side Brevo depth, despite sharing "
                  "the same platform name.",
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

    # Owner's pending-decision listing from cycles 17-19 -- rechecked, NOT actioned, per instruction.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Email-Deliverability-Specialist-for-Companies_~022118751105880279253/",
        CYCLE_TAG + " re-check per the task's explicit instruction: NO application package, "
        "draft, or proposal prepared -- that decision remains the owner's. Still open. "
        "Interviewing still 0 (unchanged). Invites sent/unanswered still 1/0 (unchanged). No "
        "job-specific Hires field has ever appeared. Last viewed by client moved to '2 days ago' "
        "(from cycle 19's 'yesterday') -- with Interviewing unchanged at 0 and no Hires field, "
        "this does not resolve anything. Client account unchanged: $2.5K spent, 9 hires, 5 "
        "active; hours flat at 76.",
    )

    # Quiet re-check note on the still-open lead from cycles 5-19.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Newsletter-Specialist-for-Campaigns-Brevo_~022120509588989804149/",
        CYCLE_TAG + " quiet re-check (per owner's standing instruction, not re-flagged): still "
        "open. Hourly rate still does not render (15th consecutive cycle); no job-specific "
        "Hires field has ever appeared. Interviewing unchanged at 2, invites 0/0. Last viewed "
        "by client '6 days ago' (vs '5 days ago' in cycle 19 -- ordinary noise). Active "
        "contracts held at 15, total spent flat at $69K, 36 hires on file, hours rose again "
        "2,046->2,058 -- ordinary continued activity on this buyer's other contracts. Not gone, "
        "not closed, nothing new to flag.",
    )

    # Re-check note on the PAYMENT_TIMELINE_UNCERTAIN "Brevo CRM and Email Setup" lead.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Brevo-CRM-and-Email-Setup_~022122535830947990577/",
        CYCLE_TAG + " re-check, with the listing's own Activity-on-this-job panel checked "
        "directly: no job-specific Hires field appears. Still open. Rate confirmed still "
        "$10-28/hr. Interviewing STILL at 4 -- now a 9TH consecutive cycle (12-20) with no "
        "further climb. Invites-sent/unanswered unchanged at 2/0. Account-level figures "
        "UNCHANGED this cycle at '$15 spent/2 hires/1 active' -- no further movement. Last "
        "viewed by client held at '2 weeks ago' (same as cycle 19). Tier not revised.",
    )

    # PeoplePerHour id-71 recheck note.
    append_note_once(
        conn,
        "https://www.peopleperhour.com/freelance-jobs/marketing-branding-sales/direct-marketers/markerters-wanted-for-sale-of-products-email-campaigns-than-4531119",
        CYCLE_TAG + " re-check (page 1 only, per standing instruction): still listed, proposals "
        "flat at 26 (same as cycle 19). Same two unanswered clarification-board questions from "
        "mid-November still sitting unanswered. Not gone, not closed, nothing new to flag.",
    )

    # Freelancer.com: second, already-closed posting from the same client as id 36, checked and
    # confirmed not a change to id 36's status.
    append_note_once(
        conn,
        "https://www.freelancer.com/projects/customer-service/brevo-hubspot-client-engagement",
        CYCLE_TAG + " note: a second, differently-dated posting from this same Indonesian "
        "client ('...-40583685', $2-8/hr) was found in this cycle's search and scraped directly "
        "-- it is explicitly marked Closed, posted 5 months ago, a separate and already-closed "
        "listing, not this live id-36 posting. No change to this row's status.",
    )

    conn.execute("""INSERT INTO automation_runs
        (run_type, started_at, finished_at, sources_scanned, opportunities_found, opportunities_qualified, errors)
        VALUES (?,?,?,?,?,?,?)""",
        ("discovery_scan", NOW, NOW, 10, len(opportunities), 0,
         "Cycle 20, the regular run following cycle 19 (2026-11-29). Followed up on all open "
         "items: owner's pending-decision listing ('Email Deliverability Specialist for 3 "
         "Companies', id 72) rechecked per explicit instruction -- NOT actioned, still open, "
         "still unfilled. (a) Newsletter Specialist for Campaigns / Brevo (id 31) rechecked "
         "once quietly -- still open, rate still unconfirmed (15th cycle), no Hires field has "
         "ever appeared, nothing new, noted only. (b) Brevo CRM and Email Setup (id 40) "
         "rechecked with the job's own Activity panel checked directly -- none appears; STILL "
         "stalled at Interviewing=4 for a 9TH consecutive cycle; account-level figures flat; "
         "tier not revised. (c) Reddit r/forhire: direct firecrawl_scrape attempted again -- "
         "blocked identically (15th consecutive cycle); the paid scrapecreators Alexandria "
         "provider was deliberately NOT used again pending the owner's go-ahead from cycle 7. "
         "(d) PeoplePerHour page 1 re-checked only -- no genuinely new in-scope listing this "
         "cycle; id-71 unchanged in substance (proposals flat at 26); two new page-1 listings "
         "read but out of scope (wholesale dealer lead-gen, property-owner sign-up lead-gen), "
         "not logged. (e) Contra (20th consecutive cycle, the identical set of cards as cycle "
         "19, no new genuine lead), the German-market search (20th consecutive cycle -- only "
         "freelancer-directory/profile pages, still zero actionable client postings), and "
         "freelance.de (14th consecutive cycle confirming no reachable client-posting section) "
         "were checked again briefly per instruction. Useme.com not re-run this cycle, prior "
         "finding assumed unchanged. Indeed/health-wellness + Brevo angle re-run -- no "
         "Brevo-specific or email-marketing-platform client posting found, consistent with "
         "cycles 13-19's low-yield treatment. Fresh Brevo/generic searches across Upwork, "
         "Freelancer.com, and Guru.com found 2 genuinely new-to-file Upwork candidates, both "
         "REJECTED: 'Professional campaign - Brevo and Instantly' (PROHIBITED Instantly "
         "requirement, plus an unusual remote-desktop-access/'no training' work arrangement); "
         "'WordPress & Brevo Email Automation Integration -- Troubleshooting & Setup' "
         "(unevidenced AFI-plugin/API-troubleshooting skill requirement -- developer work, not "
         "documented marketing-platform work -- thin $25 fixed price). A second, already-closed "
         "Freelancer.com posting from the same client as id 36 was scraped directly and "
         "confirmed closed/stale, not logged, no change to id 36. Several other resurfaced "
         "Freelancer.com/Guru.com URLs matched already-on-file IDs (27, 61, 28, 70) by exact "
         "URL, confirmed not re-logged. Direct business prospecting (master prompt section "
         "4.3/12) was not run this cycle, per the standing scope instruction. 0 new P0, 0 new "
         "P1 this cycle; the owner's pending-decision candidate from cycles 17-19 remains "
         "unactioned per instruction."))

    conn.commit()
    n = conn.execute("SELECT COUNT(*) FROM opportunities").fetchone()[0]
    print(f"Cycle 20 seeded. {n} total opportunities on file.")
    conn.close()


if __name__ == "__main__":
    main()
