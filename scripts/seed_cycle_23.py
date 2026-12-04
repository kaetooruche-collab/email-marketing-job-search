#!/usr/bin/env python3
"""Discovery cycle 23 (2026-12-04). Picks up cycle 22's open items. (OWNER'S PENDING DECISION,
IMPORTANT) 'Email Deliverability Specialist for 3 Companies' (id 72) rechecked per the task's
explicit instruction -- NO application package was prepared, that decision remains the owner's.
Still open: Interviewing still 0 (unchanged), invites sent/unanswered still 1/0 (unchanged), no
job-specific Hires field has ever appeared, client account essentially unchanged ($2.6K spent,
flat; 9 hires/5 active flat; hours up slightly 82->84). Last viewed by client moved to '6 days
ago' (from cycle 22's '5 days ago') -- staler, not fresher, but with Interviewing unchanged this
does not resolve the pending decision -- now the 7TH consecutive cycle (17-23) it has sat with
the owner, unresolved either way. (a) Newsletter Specialist for Campaigns / Brevo (id 31)
rechecked once more -- still open, hourly rate STILL does not render (18TH consecutive cycle), no
job-specific Hires field has ever appeared. Interviewing unchanged at 2, invites 0/0. Last viewed
'last week' (unchanged). Unlike cycle 22, the client account's total spend held FLAT this cycle
at $78K (hires flat at 36, active flat at 15, hours rose slightly 2,081->2,085) -- no further
account-level movement, nothing job-specific to flag. (b) Brevo CRM and Email Setup (id 40)
rechecked with the job's own Activity panel checked directly: no job-specific Hires line appears.
Interviewing STILL at 4 -- now a 12TH consecutive cycle (12-23) with no further climb.
Invites-sent/unanswered unchanged at 2/0. Rate confirmed still $10-28/hr. Last viewed by client
held at '2 weeks ago' (unchanged). Client account figures essentially flat again ($298 total
spent, 2 hires/1 active unchanged; hours ticked up by one, 24->25). Tier not revised. (c) Reddit
r/forhire: direct firecrawl_scrape attempted again (no paid scrapecreators Alexandria provider
used without the owner's go-ahead, open since cycle 7) -- failed identically, the 18TH
consecutive cycle blocked on the free method. (d) PeoplePerHour page 1 re-check (direct-marketers
category holding id 71) -- proposals now 26 (ordinary noise), the same three unanswered
clarification-board questions persist (18 Nov, two from 16 Nov) with no client response and no
new question since cycle 22. A Brevo-specific search surfaced three OLDER PeoplePerHour URLs not
previously on file ('BREVO/TELECRM Integration', 'Email broadcasts, woodpecker, brevo input and
sending', 'Brevo & Whatsapp Marketer') -- all three opened directly and confirmed STALE/ARCHIVED
(2022-2025 era postings resurfacing in search; one explicitly references emails 'last emailed in
December 2022'), not new live listings, NOT logged. (e) Contra (23RD consecutive cycle -- but
this cycle it redirected to a LOGIN WALL instead of rendering cards directly, a site-behavior
change from cycles 19-22; a site-scoped search surfaced no new genuine lead either), the
German-market search (23rd consecutive cycle -- only Brevo-tool/Fiverr-gig and directory pages,
still zero actionable client postings), and freelance.de (the previously-used dedicated query URL
now 404s; a site-scoped search in its place surfaced only freelancer PROFILE pages, never a
client project/Auftrag posting -- 17th consecutive cycle confirming no reachable client-posting
section, now via a different access path) were all checked again, kept brief as instructed.
Useme.com could NOT be actively re-confirmed this cycle: both the email-marketing category URL
used since cycle 16 and a marketing-sales fallback URL now 404 (site navigation/URL change) --
this cycle's Useme.com result is INCONCLUSIVE, not a re-confirmation of the prior 'all Finished'
finding. Guru.com rechecked directly and is UNCHANGED: same 3 postings (Internet Research &
Outreach Assistant now showing 94 quotes, still out of scope/data-entry work, not logged; ids
70/81 unchanged). A dedicated email-deliverability/SPF-DKIM-DMARC search (targeting the strongest
documented skill area directly) surfaced only already-on-file Upwork listings and third-party
documentation/Fiverr-gig pages -- no new actionable client posting. Fresh Freelancer.com search
of the email-marketing job category found THREE genuinely new-to-file candidates this cycle, ALL
REJECTED: (1) 'Email Marketing & B2B Sales Specialist - Financial Services' ($2-8 USD/hr,
40hrs/week, posted ~2hrs before discovery) -- REJECTED, the role is roughly half outbound
TELEPHONE B2B sales/business-development work for a retirement-planning-appointment lead-gen
startup, which is not evidenced anywhere in the claims register, AND the posted rate is
sub-minimum-wage for a stated full-time 40-hour week regardless of the skill question -- rejected
on both scope mismatch and economics; (2) 'Performance Partners for UK Deal Launch' (Project ID
40848480, EUR 250-750, 36 proposals already in) -- REJECTED, this is not a freelance SERVICE
engagement at all: the client wants performance/affiliate partners who ALREADY OWN an active
deal/coupon audience, email list, or publisher network to plug into their pre-launch platform for
commission -- Kaeto has no such owned distribution channel, a structural mismatch independent of
skill; (3) 'Bulk Email & WhatsApp Outreach' (Project ID 40846282, USD 30-250, 49 proposals already
in, average bid $122) -- REJECTED, the actual deliverable is a bulk-sending-infrastructure
strategy document (domain/number warm-up, throughput at scale, avoiding blocks) for large-volume
email+WhatsApp outreach -- this sits closer to the PROHIBITED cold-email/bulk-sending tooling
category than to documented managed-ESP Brevo work, compounded by saturated competition. Checked
and confirmed NOT newly logged: Upwork Brevo-specific search returned only URLs already on file
(ids 2, 60, 63, 79); a Freelancer.com Brevo-specific result matched already-on-file id 34. Direct
business prospecting (master prompt section 4.3/12) was not run this cycle, per the standing
scope instruction. 0 new P0, 0 new P1 this cycle; the owner's pending-decision candidate from
cycles 17-22 remains unactioned per instruction, now a 7th consecutive cycle. Two site-structure
changes flagged for future cycles: Contra now requires login, and both Useme.com's and
freelance.de's previously-used direct query URLs now 404 -- future cycles should re-derive
working URLs for those two rather than reuse the stale ones. Appends to the same DB. Safe to
re-run (INSERT OR IGNORE on url). See reports/2026-12-04-discovery-cycle-23.md for the full
narrative."""
import sqlite3
import pathlib
import datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "email_marketing_system.db"
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
CYCLE_TAG = "Cycle 23 (2026-12-04)"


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

    freelancer_id = conn.execute(
        "SELECT id FROM sources WHERE name = 'Freelancer.com'"
    ).fetchone()[0]

    opportunities = [
        dict(
            source_id=freelancer_id,
            title="Email Marketing & B2B Sales Specialist – Financial Services",
            client_name="U.S.-based financial-services marketing/lead-generation startup "
                         "(handle not shown pre-login)",
            url="https://www.freelancer.com/projects/email-marketing/"
                "email-marketing-sales-specialist",
            posted_at="Posted about 2 hours before this cycle's discovery; bidding window "
                      "'Ends in 6 days'",
            description="U.S. financial-services business expanding into a marketing/lead-gen "
                        "company serving financial advisors. Full-time, long-term, 40 hrs/week "
                        "role with two roughly equal halves: (1) Email Marketing & Lead "
                        "Generation -- create/launch/manage targeted campaigns, manage large "
                        "contact databases, monitor deliverability/bounce/sender reputation, "
                        "A/B testing; (2) Business Development & Outbound Sales -- research "
                        "financial advisors, make OUTBOUND TELEPHONE CALLS to sell a "
                        "pay-per-appointment service, acquire and onboard new advisor "
                        "customers, maintain CRM records.",
            required_skills="Email marketing/deliverability/A-B-testing (evidenced, matches "
                             "documented strengths) PLUS outbound telephone B2B sales and "
                             "business development (NOT evidenced anywhere in the claims "
                             "register -- no phone-sales experience documented). Roughly half "
                             "the stated role is outside documented skills.",
            budget_amount=None, budget_currency="USD",
            budget_type="Hourly, $2.00-$8.00/hr, stated 40 hrs/week (full-time)",
            payment_platform="Freelancer.com (Milestone/escrow payment system; not "
                              "independently tested for TRNC per evidence/payment-routing.md)",
            client_history="Brand-new posting (2 hours old at discovery); no visible "
                            "established client history pre-login.",
            verification_status="UNVERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Scope mismatch plus economics: roughly half the role is outbound "
                             "telephone B2B sales/business development, not evidenced anywhere "
                             "in the claims register, and the posted $2-8/hr rate for a stated "
                             "full-time 40-hour week is sub-minimum-wage economics for what is "
                             "in substance a full-time job dressed as a freelance listing. "
                             "Rejected on both grounds independently.",
            est_days_to_accessible_payment=None,
            score_probability_win=1, score_time_to_payment=10, score_skill_match=2,
            score_payment_certainty=2, score_compensation=1, score_client_credibility=2,
            score_repeat_potential=3, score_total=21,
            score_rationale="The email-marketing half of the role is a real skill match, but "
                            "the outbound-telephone-sales half is unevidenced and the posted "
                            "hourly rate is sub-minimum-wage for a stated 40-hour week -- "
                            "rejected on scope mismatch and economics, not scored up for the "
                            "partial skill fit.",
            status="open",
            notes="New-to-file Freelancer.com URL this cycle. Logged for completeness; not "
                  "actionable given the scope mismatch and pay level.",
        ),
        dict(
            source_id=freelancer_id,
            title="Performance Partners for UK Deal Launch",
            client_name="Pre-launch online deal/penny-auction platform, United Kingdom "
                         "(primary market); Freelancer.com Project ID 40848480",
            url="https://www.freelancer.com/projects/email-marketing/"
                "performance-partners-for-deal-launch",
            posted_at="Posted about 20 hours before this cycle's discovery; bidding window "
                      "'Ends in 6 days'; 'Active 2 hours ago'",
            description="Pre-launch online deal/penny-auction platform seeking established "
                        "Performance Marketers, Media Buyers, Email Marketers, and Deal/Coupon "
                        "Publishers who ALREADY possess active audiences and proven traffic "
                        "infrastructure (deal/coupon websites, high-engagement email lists, "
                        "affiliate/publisher networks) in the UK/US/AU/NZ, to drive paid "
                        "purchases for a commission (CPA/percentage on purchases). Explicitly "
                        "'No Build-from-Scratch Campaigns' -- wants partners with existing "
                        "reach, not freelancers who will build an audience.",
            required_skills="Requires an ALREADY-OWNED active distribution channel (deal "
                             "website, email list with existing subscribers, or publisher "
                             "network) in the target GEOs -- this is a structural requirement, "
                             "not a skill gap. Kaeto has no owned audience or publisher network "
                             "of this kind; his documented experience is managing an employer's "
                             "Brevo infrastructure, not owning independent distribution.",
            budget_amount=None, budget_currency="EUR",
            budget_type="Commission-based (CPA / percentage on purchases), stated budget range "
                         "€250-750 EUR (likely a placeholder for the platform's bid "
                         "minimum, not a guaranteed freelancer payment)",
            payment_platform="Freelancer.com (commission/performance-based; not independently "
                              "tested for TRNC per evidence/payment-routing.md)",
            client_history="Pre-launch platform; 36 proposals already placed; 'Active 2 hours "
                            "ago' -- client is actively engaged with the listing.",
            verification_status="UNVERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Structural mismatch, not a skill or pay problem: this is a call "
                             "for affiliate/performance partners who already own an audience or "
                             "distribution channel, explicitly NOT a request for someone to "
                             "build or manage campaigns from scratch. Kaeto has no owned email "
                             "list, deal website, or publisher network to offer -- the "
                             "opportunity does not fit a freelancer providing managed-ESP "
                             "services, independent of Brevo/deliverability skill.",
            est_days_to_accessible_payment=None,
            score_probability_win=1, score_time_to_payment=20, score_skill_match=1,
            score_payment_certainty=1, score_compensation=1, score_client_credibility=2,
            score_repeat_potential=1, score_total=27,
            score_rationale="Lowest-fit candidate this cycle on structure rather than skill: "
                            "the client wants partners with an existing owned audience, which "
                            "Kaeto does not have, and payment is commission-only with no "
                            "guaranteed compensation -- rejected as a category mismatch, not "
                            "scored up for the credible-sounding commission structure.",
            status="open",
            notes="New-to-file Freelancer.com URL this cycle. Logged for completeness; not "
                  "actionable since it requires an owned audience/distribution channel Kaeto "
                  "does not have, independent of skill fit.",
        ),
        dict(
            source_id=freelancer_id,
            title="Bulk Email & WhatsApp Outreach",
            client_name="Individual/small client (handle not shown pre-login); Freelancer.com "
                         "Project ID 40846282",
            url="https://www.freelancer.com/projects/api-integration/"
                "bulk-email-whatsapp-outreach",
            posted_at="Posted 2 days before this cycle's discovery; bidding window 'Ends in 6 "
                      "days'; 'Active 2 days ago'",
            description="Client wants a written, end-to-end strategy document (plus optionally "
                        "execution) for sending a large volume of promotional emails and "
                        "WhatsApp messages to leads, covering list preparation, platform "
                        "selection, message scheduling, deliverability tactics, opt-out "
                        "handling, and technical setup to scale without triggering blocks/bans. "
                        "Explicitly asks for 'the exact tools, software, APIs' used, domain/"
                        "number warm-up approach, and realistic daily throughput for both "
                        "channels.",
            required_skills="Deliverability/sender-reputation knowledge is relevant in the "
                             "abstract, but the actual ask -- a bulk-sending infrastructure "
                             "blueprint with domain/number warm-up at scale to avoid blocks -- "
                             "sits closer to the PROHIBITED cold-email/bulk-sending "
                             "infrastructure category (the same category that sank a "
                             "similarly-scoped Upwork listing in cycle 22) than to anything in "
                             "the documented Brevo managed-ESP skillset. No specific ESP is "
                             "named or required.",
            budget_amount=None, budget_currency="USD",
            budget_type="Fixed price, $30.00-$250.00",
            payment_platform="Freelancer.com (Milestone/escrow payment system; not "
                              "independently tested for TRNC per evidence/payment-routing.md)",
            client_history="Not independently visible pre-login; 49 proposals already placed, "
                            "'Active 2 days ago,' average bid $122 USD -- a saturated listing.",
            verification_status="UNVERIFIED",
            priority_tier="REJECTED",
            rejection_reason="Scope/evidence mismatch: the deliverable requested is a "
                             "bulk-sending-infrastructure strategy document (domain/number "
                             "warm-up, throughput at scale, avoiding spam blocks) rather than "
                             "managed-ESP campaign work -- this sits closer to the PROHIBITED "
                             "cold-email/bulk-sending tooling category than to documented Brevo "
                             "experience. Already 49 proposals in against a $30-250 budget with "
                             "an average bid of $122 -- saturated competition compounding the "
                             "evidence gap.",
            est_days_to_accessible_payment=None,
            score_probability_win=1, score_time_to_payment=8, score_skill_match=2,
            score_payment_certainty=3, score_compensation=2, score_client_credibility=2,
            score_repeat_potential=1, score_total=19,
            score_rationale="Deliverability knowledge is tangentially relevant, but the real "
                            "ask -- a blueprint for bulk/bypass-block sending at scale -- is "
                            "closer to prohibited cold-email tooling than to documented Brevo "
                            "work, and 49 proposals are already in against a small budget -- "
                            "rejected on scope and saturation together.",
            status="open",
            notes="New-to-file Freelancer.com URL this cycle. Logged for completeness; rejected "
                  "on scope/evidence grounds independent of the saturated competition.",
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

    # Owner's pending-decision listing from cycles 17-22 -- rechecked, NOT actioned, per instruction.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Email-Deliverability-Specialist-for-Companies_~022118751105880279253/",
        CYCLE_TAG + " re-check per the task's explicit instruction: NO application package, "
        "draft, or proposal prepared -- that decision remains the owner's. Still open. "
        "Interviewing still 0 (unchanged). Invites sent/unanswered still 1/0 (unchanged). No "
        "job-specific Hires field has ever appeared. Last viewed by client moved to '6 days ago' "
        "(from cycle 22's '5 days ago') -- staler, not fresher, but with Interviewing unchanged "
        "at 0 and no Hires field, this does not resolve anything either way; the listing has not "
        "quietly died or been filled off-platform. Client account essentially unchanged: $2.6K "
        "spent (flat), 9 hires/5 active flat; hours up slightly 82->84. Now the 7th consecutive "
        "cycle (17-23) this decision has sat with the owner.",
    )

    # Quiet re-check note on the still-open lead from cycles 5-22.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Newsletter-Specialist-for-Campaigns-Brevo_~022120509588989804149/",
        CYCLE_TAG + " quiet re-check (per owner's standing instruction, not re-flagged): still "
        "open. Hourly rate still does not render (18th consecutive cycle); no job-specific "
        "Hires field has ever appeared. Interviewing unchanged at 2, invites 0/0. Last viewed "
        "by client 'last week' (unchanged). Unlike cycle 22, the client account's total spend "
        "held FLAT this cycle at $78K (hires flat at 36, active flat at 15, hours rose slightly "
        "2,081->2,085) -- no further account-level movement this time. Not gone, not closed, "
        "nothing job-specific to flag.",
    )

    # Re-check note on the PAYMENT_TIMELINE_UNCERTAIN "Brevo CRM and Email Setup" lead.
    append_note_once(
        conn,
        "https://www.upwork.com/freelance-jobs/apply/Brevo-CRM-and-Email-Setup_~022122535830947990577/",
        CYCLE_TAG + " re-check, with the listing's own Activity-on-this-job panel checked "
        "directly: no job-specific Hires field appears. Still open. Rate confirmed still "
        "$10-28/hr. Interviewing STILL at 4 -- now a 12TH consecutive cycle (12-23) with no "
        "further climb. Invites-sent/unanswered unchanged at 2/0. Last viewed by client held at "
        "'2 weeks ago' (unchanged). Client account figures essentially flat again ($298 total "
        "spent, 2 hires/1 active unchanged; hours ticked up by one, 24->25). Tier not revised.",
    )

    # PeoplePerHour id-71 recheck note.
    append_note_once(
        conn,
        "https://www.peopleperhour.com/freelance-jobs/marketing-branding-sales/direct-marketers/markerters-wanted-for-sale-of-products-email-campaigns-than-4531119",
        CYCLE_TAG + " re-check (page 1 only, per standing instruction): still listed, proposals "
        "now 26 (ordinary noise). The same three unanswered clarification-board questions "
        "persist (18 Nov, plus two from 16 Nov) with no client response; no new question "
        "appeared since cycle 22. Not gone, not closed.",
    )

    conn.execute("""INSERT INTO automation_runs
        (run_type, started_at, finished_at, sources_scanned, opportunities_found, opportunities_qualified, errors)
        VALUES (?,?,?,?,?,?,?)""",
        ("discovery_scan", NOW, NOW, 10, len(opportunities), 0,
         "Cycle 23. Followed up on all open items: owner's pending-decision listing ('Email "
         "Deliverability Specialist for 3 Companies', id 72) rechecked per explicit instruction "
         "-- NOT actioned, still open, still unfilled, now a 7th consecutive cycle (17-23) "
         "pending with the owner. (a) Newsletter Specialist for Campaigns / Brevo (id 31) "
         "rechecked once quietly -- still open, rate still unconfirmed (18th cycle), client "
         "account spend held flat this cycle rather than climbing further. (b) Brevo CRM and "
         "Email Setup (id 40) rechecked with the job's own Activity panel checked directly -- "
         "STILL stalled at Interviewing=4 for a 12TH consecutive cycle; client account "
         "essentially flat; tier not revised. (c) Reddit r/forhire: direct firecrawl_scrape "
         "attempted again -- blocked identically (18th consecutive cycle); paid scrapecreators "
         "provider deliberately NOT used again pending the owner's go-ahead from cycle 7. (d) "
         "PeoplePerHour page 1 re-checked -- id-71 unchanged (3 unanswered clarification "
         "questions persist); a Brevo-specific search surfaced three OLDER PeoplePerHour URLs, "
         "all confirmed stale/archived 2022-2025 postings, NOT logged. (e) Contra (23rd "
         "consecutive cycle, but this cycle redirected to a login wall instead of rendering "
         "cards directly -- a site-behavior change), the German-market search (23rd consecutive "
         "cycle, zero actionable client postings), and freelance.de (previously-used query URL "
         "now 404s; site-scoped search surfaced only freelancer profile pages -- 17th "
         "consecutive cycle confirming no reachable client-posting section) were all checked "
         "again briefly per instruction. Useme.com could NOT be actively re-confirmed this "
         "cycle: both its email-marketing category URL and a marketing-sales fallback URL now "
         "404 -- this cycle's result is INCONCLUSIVE, not a re-confirmation of the prior 'all "
         "Finished' finding. Guru.com rechecked directly and is UNCHANGED (same 3 postings, ids "
         "70/81 confirmed). A dedicated email-deliverability/SPF-DKIM-DMARC search surfaced only "
         "already-on-file listings and third-party documentation pages -- no new actionable "
         "client posting. Fresh Freelancer.com search found THREE genuinely new-to-file "
         "candidates, ALL REJECTED: (1) 'Email Marketing & B2B Sales Specialist - Financial "
         "Services' ($2-8/hr, 40hrs/week) -- REJECTED, roughly half outbound telephone B2B "
         "sales work not evidenced, plus sub-minimum-wage economics for a stated full-time "
         "role; (2) 'Performance Partners for UK Deal Launch' (36 proposals, commission-based) "
         "-- REJECTED, not a freelance service engagement -- requires an already-owned "
         "audience/distribution channel Kaeto does not have, a structural mismatch independent "
         "of skill; (3) 'Bulk Email & WhatsApp Outreach' (49 proposals, avg bid $122) -- "
         "REJECTED, the real ask is a bulk-sending-infrastructure blueprint bordering on the "
         "PROHIBITED cold-email tooling category, compounded by saturated competition. Checked "
         "and confirmed NOT newly logged: Upwork Brevo-specific search returned only URLs "
         "already on file (ids 2, 60, 63, 79); a Freelancer.com result matched already-on-file "
         "id 34. Direct business prospecting (master prompt section 4.3/12) was not run this "
         "cycle, per the standing scope instruction. 0 new P0, 0 new P1 this cycle; the owner's "
         "pending-decision candidate from cycles 17-22 remains unactioned per instruction, now "
         "a 7th consecutive cycle. Two site-structure changes flagged for future cycles: Contra "
         "now requires login, and both Useme.com's and freelance.de's previously-used direct "
         "query URLs now 404."))

    conn.commit()
    n = conn.execute("SELECT COUNT(*) FROM opportunities").fetchone()[0]
    print(f"Cycle 23 seeded. {n} total opportunities on file.")
    conn.close()


if __name__ == "__main__":
    main()
