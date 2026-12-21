# Tanmay's Work — 80 Days to Stay

Running log of everything I've built, learned, and need to do next on this project.

---

## Project Overview

**80 Days to Stay** — Humanitarians.ai (501c3) volunteer project led by Prof. Nik Bear Brown (Northeastern).

**Mission:** Build a platform that connects international students on OPT/H1B with funded startups that can sponsor visas — using public SEC data to find companies with capital, mapping them to their ATS, and scraping live job listings + direct contact emails.

**Why it matters:** International students apply to 2x as many jobs but get 30% fewer offers — not because of skill, but because ATS systems auto-reject anyone who checks "requires sponsorship." This platform bypasses that by surfacing which startups *can* hire them and giving direct founder contacts.

**My role:** PM for Jobs & Agents groups (promoted Nov 9, confirmed by Nik Nov 10). Joined Oct 2026 as contributor.

**Contact:**
- Nik Bear Brown — project lead · nikbearbrown@gmail.com · bear@humanitarians.ai · Office hours Tue 7 PM EST via Teams
- hr@humanitarians.ai — general org contact / renewals
- Sanjana Alapati — Jobs / Reallocation Engine · sanjanaalapati02@gmail.com
- Abisha — Jobs / AI Jobs Platform · email unknown
- Mohan Krishna Thiriveedhi — Agents / Project Ledger · mohankrishnathiriveedhi27@gmail.com
- Simba Chinombe — Agents / Mycroft · email unknown (check Nov 12 intro email)
- Asavari Shejwal — Agents / Mycroft SEC Agent · shejwal.a@northeastern.edu

**Repo (Nik's):** https://github.com/nikbearbrown/80-Days-to-Stay
**My fork:** https://github.com/TanmaySangam18/80-Days-to-Stay
**Live platform:** https://jobs.humanitarians.ai/ (updated Oct 29, 2026)

---

## What I Built

### 1. Email Scraper (`ATS_Scripts/scrapers/email_scraper/scraper.py`)

**Closes:** [Issue #9](https://github.com/nikbearbrown/80-Days-to-Stay/issues/9)
**Status:** ✅ Merged into main (Oct 2026)

Playwright-based scraper that finds publicly listed email addresses on funded startup websites so students can cold-reach founders directly — bypassing the ATS that auto-rejects them.

**How to run:**
```bash
cd ATS_Scripts/scrapers/email_scraper
pip install -r ../../requirements.txt
playwright install chromium

python3 scraper.py --input ../../../80_Days_CSV/mapped_student_employment_targets_v3.csv --limit 20
python3 scraper.py --input ../../../80_Days_CSV/mapped_student_employment_targets_v3.csv
python3 scraper.py --input ../../../80_Days_CSV/mapped_student_employment_targets_v3.csv --resume
```

**Live test (Oct 18, 2026 — 20 companies):** 3/12 with valid URLs returned emails. Hit rate ~25% → ~200–250 emails expected at scale across full 1K dataset.

---

### 2. Ashby ATS Scraper (`ATS_Scripts/scrapers/ashby/scraper.py`)

**Branch:** `tanmay/feature-ashby-scraper` (pushed Oct 28, 2026 — PR pending)
**Status:** Built and pushed, awaiting Nik's PR review

Hits Ashby's public job-board API (no auth). Derives slugs from company names in the master CSV, writes a jobs CSV (one row per opening) and a per-company summary CSV. Supports `--resume`.

**How to run:**
```bash
cd ATS_Scripts/scrapers/ashby
pip install requests
python3 scraper.py --input ../../../80_Days_CSV/mapped_student_employment_targets_v3.csv --limit 20
python3 scraper.py --input ../../../80_Days_CSV/mapped_student_employment_targets_v3.csv --resume
```

---

### 3. SmartRecruiters ATS Scraper (`ATS_Scripts/scrapers/smartrecruiters/scraper.py`)

**Branch:** `tanmay/feature-smartrecruiters-scraper`
**PR:** [#12 on nikbearbrown/80-Days-to-Stay](https://github.com/nikbearbrown/80-Days-to-Stay/pull/12) — opened Dec 21, 2026
**Status:** ✅ Built and pushed, awaiting Nik's review

Hits SmartRecruiters' public Company Jobs API (no auth). Derives PascalCase slugs from company names, pages through all results with offset/limit=100, writes `sr_jobs.csv` (per-job) and `sr_summary.csv` (per-company). Supports `--resume`.

**How to run:**
```bash
cd ATS_Scripts
pip install -r requirements.txt
python3 scrapers/smartrecruiters/scraper.py \
    --input 80_Days_CSV/mapped_student_employment_targets_v3.csv --limit 20
python3 scrapers/smartrecruiters/scraper.py \
    --input 80_Days_CSV/mapped_student_employment_targets_v3.csv --resume
```

---

## Pipeline Position

```
SEC Form D data
      ↓
Master company CSV (SEC + H1B data merged)
      ↓
ATS scrapers — Greenhouse, Lever, Ashby, etc. (which jobs are open)
      ↓
Email scraper (how to reach someone)
      ↓
[NEW — Build-to-Apply module, see below]
      ↓
Student sends targeted outreach to founder directly — no ATS
```

---

## Team — Who Reports to Me (as of Nov 14, 2026)

| Contributor | Project | Current Work | Status |
|-------------|---------|-------------|--------|
| Sanjana Alapati | Reallocation Engine / Jobs | Job Liveness scoring (implemented + tested locally, PR pending merge); collaborating with Abisha on AI Jobs platform analytics + product direction. | ✅ Active — replied Nov 13. Awaiting Wed EOD update. |
| Abisha | AI Jobs Platform / Analytics | Working with Sanjana on AI Jobs platform — scope being defined. | ✅ Active. Awaiting Wed EOD update. |
| **Mohan Krishna Thiriveedhi** | **Agents — Project Ledger** | Project Ledger live at humanitarians.ai/ledger. 182 hrs over 7 weeks. 7 videos in Drive (no public links yet). Fellows folder correctly set up. ⚠️ README lists PM as Nina Harris — needs correction. | ✅ Call done Thu Nov 19 2 PM. Next: weekly Wed EOD updates, public video links, README fix. |
| Simba Chinombe | Mycroft — Adaptive Model Routing Gateway | Sprint 12/15 in progress: resolving unnamed model pricing + 4× token budget. "Always cheap" policy live — 31% cheaper + 31% faster. | ✅ Active. Awaiting Wed EOD update. |
| **Asavari Shejwal** | **Mycroft — SEC Filings Financial Metrics Agent** | 46/46 metrics, 10-company golden set, 9 Brutalist videos (not yet uploaded). Transitioning off SEC agent. Compliance gap: no weekly reports since Oct 31. | 🔴 Nik flagged gap Nov 18. She committed to full remediation by **Fri Nov 20**: videos + frictional logs + hours report. Tanmay replied confirming she reports to him. Renewal pending completion of remediation. |

**Agents group projects I now manage:** Dayhoff, Madison*, Musinique, Mycroft, Popper
**Jobs group projects:** 80 Days to Stay / Reallocation Engine
*Nina retains Madison day-to-day; contributors still report to me per Nik's email.

---

## Simba Chinombe — Mycroft Sprint Tracker (as of Nov 12, 2026)

Sprint file: `mycroft-sprint-status-nov12.xlsx` (shared via email Nov 13)
**11 of 15 sprints complete.**

**Key result:** "Always cheap" routing policy (0.3.0) is live — 31% cheaper and 31% faster at equivalent accuracy vs. mixed routing. Cheap model scores 92%, same as the expensive model (which costs 3.1× more).

**Sprint 12 (current, Nov 9–14):** Blocker — real Mycroft requests name a model with no published price and ask for 4× the token budget. Must find priced equivalent and validate whether 2,000-token default is a measured need or inherited default.

**Sprint 13–15:** Wire gateway into real recipe (contradiction-detection agent) → confirm/withdraw 31% savings finding → package + hand over.

**Open items (Simba's backlog — not my place to direct, just aware):**
- `contra-003` / `extract-004` need a second reader (every wrong answer in baseline rests on these)
- API key exposed 4 times — needs rotation
- Sprint 11 PR staged but not merged to main
- Fellows write-ups sprints 6–11 missing (renewal folder assessed on this)
- Run-log gaps in sprints 5 + 7

---

## What's Already Built by the Team

| Contributor | Work |
|-------------|------|
| Saurabh Srivastava | Infrastructure skeleton — shared logger, rate limiter, schema validator, retry utils |
| Bharath Bhaskar | Workable ATS research doc |
| Abhinav Pandey | Web agent for fetching company URLs, SEC data scripts |
| Prof. Nik | Greenhouse + Lever reference scrapers (need testing/validation) |
| Sanjana Alapati | Job Liveness scoring extension (in progress, Nov 2026) |

---

## What's Still Open in the Repo

| Issue | Status | Notes |
|-------|--------|-------|
| #9 Email scraper | ✅ Built + merged | Done |
| Ashby scraper | ✅ Built, PR open | Awaiting review |
| Greenhouse scraper validation | Open | Scripts exist but untested at scale |
| Lever scraper validation | Open | Same |
| SmartRecruiters scraper | ✅ Built, [PR #12](https://github.com/nikbearbrown/80-Days-to-Stay/pull/12) open | Tier 1 |
| Workable scraper | Open | Tier 2 — Bharath has research |
| BambooHR / JazzHR | Open | Tier 2 |
| Workday scraper | Open | Tier 3 — hardest, JS-heavy |
| JD classifier + GitHub matcher | Proposed | See Build-to-Apply below |
| MongoDB ingestion script | Open | Phase 4 |
| Frontend job board | Open | Phase 6 — React + Tailwind |

---

## Next Steps

- [x] Send email to hr@humanitarians.ai ✅ Oct 20, 2026
- [x] Reply to HR welcome email ✅ Oct 20, 2026
- [x] Nik responded ✅ Oct 21, 2026 — confirmed Ashby/SmartRecruiters as Tier 1 priorities
- [x] Ashby scraper built and pushed ✅ Oct 28, 2026
- [x] Foundly Hire pitched to Nik ✅ Oct 28, 2026
- [x] Nik replied with feedback ✅ Oct 29, 2026 — see Nik's Feedback section below
- [x] Build-to-Apply write-up drafted ✅ Nov 1, 2026 — ready to send
- [x] Build-to-Apply write-up sent to Nik ✅ (before Nov 9, 2026)
- [x] Nik promoted Tanmay to PM for all Agents projects ✅ Nov 9, 2026 — confirmed by Cole (Robert Harris)
- [x] Replied to PM thread accepting role + introduced self to Nina ✅ Nov 9, 2026
- [x] Follow-up reply to Build-to-Apply thread sent ✅ Nov 10, 2026 — asked Nik to confirm scope, requested onboarding on Mycroft/Madison/Lyrical Literacy, flagged Nina's volunteers
- [x] Nina replied ✅ Nov 10, 2026 — scope clarified: Tanmay PM for Jobs project only. Nina keeps Madison + Lyrical Literacy. Mohan (technical) joining Jobs team. Ankita/Yatra/Agrima going to Madison.
- [x] Replied to Nina ✅ Nov 10, 2026 — confirmed, said looking forward to Mohan
- [x] Nik sent org-wide email ✅ Nov 10, 2026 — officially announced Tanmay as PM for Agents + Jobs groups to all fellows. All Agents/Jobs contributors now report to Tanmay.
- [x] Nik confirmed in separate reply ✅ Nov 10, 2026 — "The foundry is fine. All agents team people must report to you every week."
- [x] Sanjana Alapati introduced herself ✅ Nov 11, 2026 — working on Job Liveness scoring extension + planning job application tracking dashboard. Sent professional PM reply.
- [x] Replied to Nik's confirmation ✅ Nov 11, 2026 — acknowledged PM scope, committed to weekly team reporting
- [x] Weekly PM routine established ✅ Nov 11, 2026 — see PM Routine section below
- [x] Replied to Sanjana Alapati ✅ Nov 13, 2026 — clarified team structure (Sanjana + Mohan = data layer, Sanjana + Abisha = platform/frontend), set weekly cadence, asked for Thu update for Friday report
- [x] Replied to Simba Chinombe (Mycroft) ✅ Nov 13, 2026 — acknowledged sprint tracker (11/15 done, "always cheap" policy, 31% savings), asked for next steps only
- [x] Emailed Nina ✅ Nov 13, 2026 — asked for Mohan's email directly since he hasn't reached out
- [x] PM Dashboard built ✅ Nov 13, 2026 — ~/Desktop/DESKTOP/80-Days-to-Stay/pm-dashboard.html
- [x] PM Dashboard deployed live ✅ Nov 13, 2026 — https://pm-dashboard-deploy.vercel.app (Tanmay's frictional log baked in, shareable with Nik)
- [x] Frictional Log written ✅ Nov 13, 2026 — baked into dashboard, also shareable via Vercel link above
- [x] **Renewal email sent** ✅ Fri Nov 13, 2026 — emailed HR@Humanitarians.ai + CC Nik
- [x] **Asavari Shejwal renewal approved** ✅ Nov 14, 2026 — endorsed by Tanmay, Nik + HR + Nina CC'd
- [x] **Contributor Update Request sent** ✅ Nov 17, 2026 — full team, Wed EOD deadline, BCC'd Nik
- [x] **PM Weekly Report sent to Nik** ✅ Nov 17, 2026 — with dashboard link. Was 4 days late.
- [x] **Mohan Krishna reached out** ✅ Nov 16, 2026 — mohankrishnathiriveedhi27@gmail.com, Agents / Project Ledger
- [x] **Fellows folder created** ✅ Nov 14, 2026 — wrong repo initially
- [x] **Fellows folder PR submitted** ✅ Nov 17, 2026 — PR #409 to nikbearbrown/humanitarians-youtube
- [x] **Dashboard deployed** ✅ Nov 17–18, 2026 — https://pm-dashboard-deploy.vercel.app (light theme, all 6 contributors, live data)
- [x] **Wed EOD updates received** ✅ Nov 18 — Sanjana (PR #93, 2 videos, log ✅) + Simba (238 tests, 2 videos, log ✅). Abisha, Mohan, Asavari — no reply.
- [x] **Replied to Asavari compliance thread** ✅ Nov 18 — confirmed she reports to Tanmay, held her to Nov 20 deadline
- [x] **Replied to Sanjana weekly update** ✅ Nov 18
- [x] **Mohan call scheduled** ✅ Thu Nov 19 2:00–2:20 PM EST. Agreement: 11/01/2026 – 01/31/2027
- [x] **THIS WEEKEND — Record + post 2 Brutalist videos** ✅ Nov 23, 2026 — ATS Explainer + PM Week 2 Progress Update. Hosted on Northeastern SharePoint.
- [x] **THIS WEEKEND — Document hours** ✅ Nov 23 — honest estimates in renewal report. Two weeks below 20 hrs disclosed.
- [x] **Thu Nov 19 2 PM** — Mohan call ✅ done. Project Ledger live at humanitarians.ai/ledger. 182 hrs, 7 videos in Drive, fellows folder correct. ⚠️ README lists Nina as PM.
- [x] **Mon Nov 23 HARD DEADLINE** — Renewal email sent ✅ — approved by Nik same day: "This is fine." (4:56 PM)
- [x] **Mon Nov 23** — PR #10 (email scraper) + PR #11 (Ashby scraper) opened to nikbearbrown/80-Days-to-Stay ✅
- [x] **Mon Nov 23** — PR #409 bumped with comment to Nik ✅ — still awaiting merge
- [x] **Mon Nov 23** — Volunteer agreement filled + signed + sent to Nina as PDF ✅ — `Tanmay_Sangam_Name_Agreement.pdf`, duration 12/01/2026–02/28/2027
- [x] **Mon Nov 23** — Anjana Nambiar replied ✅ — added to tracker, Wednesday EOD cadence set
- [x] **Mon Nov 23** — Uday Sonawane replied ✅ — added to tracker, confirmed reporting to Tanmay only (not Sanjana), team meeting coming
- [x] **Tue Nov 24** — Tanmay Vivek Kulkarni introduced himself ✅ — Mycroft Financial Services Recipes, 24 films/12 weeks, 313.7 hrs, 9 merged PRs. Added to tracker + dashboard.
- [x] **Tue Nov 24** — Endorsed Tanmay K. renewal ✅ — replied on his renewal thread to hr/bear
- [x] **Tue Nov 24** — Uday confirmed team meeting cadence ✅ — weekly meeting, calendar invite pending
- [ ] **PR #409** — still open, NOT merged by Nik as of Dec 3. tanmay-s folder missing from fellows/. Bump Nik again.
- [ ] **Ashby PR #11** — awaiting Nik review
- [ ] **Email scraper PR #10** — awaiting Nik review
- [x] **Dec 1 DEADLINE** — slides.html built + pushed to TanmaySangam18/humanitarians-youtube/fellows/tanmay-s/slides.html ✅ Nov 24
- [x] **Frictional log Nov 16–22** — written + committed to 2026-11-16-pm-week2/FRICTIONAL.md ✅ (was already done as part of renewal Nov 23)
- [x] **Frictional log Nov 23–29** — written + committed to 2026-11-23-pm-week3/FRICTIONAL.md ✅ Nov 24
- [ ] **Weekly team meeting** — send calendar invite to all 8+ contributors
- [x] **Dec 21** — SmartRecruiters ATS scraper built + PR #12 opened to nikbearbrown/80-Days-to-Stay ✅
- [ ] **Jan 7** — Greenhouse + Lever scraper validation at scale
- [x] **Dec 3** — Replied to Anjana Nambiar ✅ — slides.html format guidance sent (5–7 slides, HTML, keyboard nav, reference tanmay-s folder)
- [x] **Dec 3** — Replied to Tanmay Vivek Kulkarni ✅ — acknowledged PRs #90, #94, #97 merged; affirmed What-If Simulation Agent plan; Friday EOD check-in
- [x] **Dec 3** — Replied to Om Mali ✅ — malion9393@gmail.com, Mycroft contributor. 3 consecutive weekly video reports (Nov 9–29). Onboarded to weekly update cadence, frictional log, slides.html. Asked for GitHub ID.
- [x] **Dec 3** — Emailed Nik ✅ — CrossAgent deck follow-up (sent Thanksgiving week) + PR #409 bump. Reply on CrossAgent thread. Offered to walk through deck at Tuesday office hours.
- [x] **Abisha chase** — email found (yadukoot.a@northeastern.edu) via Sanjana Dec 6. She is Nik's TA. Direct email sent Dec 10. New deadline Fri Dec 12.
- [ ] **Weekly team meeting calendar invite** — pending day/time/platform decision.
- [x] **Fri Dec 5 (sent Dec 6)** — PM weekly report sent to Nik ✅ — 1 day late
- [x] **Sun Dec 6** — Replied to Nik Frictional PM email ✅ — confirmed Wed EOD cutoff, team relay sent
- [x] **Sun Dec 6** — Team relay email sent ✅ — Frictional PM instructions to all 9 contributors
- [x] **Sun Dec 6** — Frictional log Dec 1–6 written ✅ — 2026-12-01-pm-week4/FRICTIONAL.md
- [x] **Sun Dec 6** — slides.html Dec 1–6 built ✅ — fellows-local/slides/slides.html (7 slides)
- [x] **Sun Dec 6** — Escalated Asavari ✅ — hard deadline Mon Dec 7 sent
- [x] **Sun Dec 6** — Chased Abisha through Sanjana ✅ — Sanjana replied with email + forwarded message
- [x] **Sun Dec 6** — Replied to Nilay Raut ✅ — welcome + onboarding sent
- [x] **Sun Dec 6** — Replied to Muskan Khandelwal ✅ — welcome + onboarding sent
- [x] **Sun Dec 6** — Replied to Sanjana ✅ — slides.html weekly + frictional log confirmed
- [x] **Sun Dec 6** — Emailed Mohan ✅ — Drive video links public requested
- [ ] **Sun Dec 6** — Bump Nik on PR #409 ⚠️ STILL OPEN — tanmay-s NOT on nikbearbrown main

---

### Dec 7–10, 2026 — Frictional PM Week 1

- [x] **Dec 7–10** — Frictional PM Week 1 completed ✅ — 7/12 submitted by Wed EOD
- [x] **Dec 8** — Reviewed and approved Sanjana Alapati Milestone 1 (BIE Job-Search Prototype) — merged to main ✅
- [x] **Dec 9** — Received Nik email: Sanjana Rao last day Dec 11; her 10 contributors handed off to Tanmay starting Dec 14 ✅
- [x] **Dec 9** — Responded to Mohan scheduling conflict — proposed call Thu Dec 10 after 3 PM EST ✅
- [x] **Dec 9** — Emailed Nik re: Nilay repo access (CC Tanmay) — awaiting reply ✅
- [x] **Dec 9** — Received Keya Goswami proactive check-in (joins Dec 14) — acknowledged ✅
- [x] **Dec 9** — Received Muskan Khandelwal weekly update — acknowledged ✅
- [x] **Dec 10** — Received Anjana Nambiar weekly update (fully compliant) ✅
- [x] **Dec 10** — Received Simba Chinombe weekly update (fully compliant) ✅
- [x] **Dec 10** — Received Sanjana Alapati weekly update (fully compliant, PR #93 still unmerged) ✅
- [x] **Dec 10** — Received Nilay Raut weekly update (compliant, on PR branch — no push access yet) ✅
- [x] **Dec 10** — Received Uday Sonawane weekly update (Drive links — not verified public) ✅
- [x] **Dec 10** — Frictional log Dec 7–10 written ✅ — 2026-12-07-pm-week5/FRICTIONAL.md pushed to TanmaySangam18/humanitarians-youtube
- [x] **Dec 10** — slides.html Dec 7–10 updated ✅ — pushed to TanmaySangam18/humanitarians-youtube/fellows/tanmay-s/slides.html
- [x] **Dec 10 (Thu)** — Sent Email A to Mohan ✅ — submit REPORT.md + FRICTIONAL.md today; next = preview site (PR #16 blocker)
- [x] **Dec 10 (Thu)** — Sent Email B to Tanmay K. ✅ — missing Week 1, post today
- [x] **Dec 10 (Thu)** — Sent Email C to Om Mali ✅ — acknowledged Dec 1–6 sub, need Dec 7–10 folder
- [x] **Dec 10 (Thu)** — Asavari resigned ✅ — uploaded final work, left org. Reply sent acknowledging, pointed to HR.
- [x] **Dec 10 (Thu)** — Direct email to Abisha ✅ — yadukoot.a@northeastern.edu, deadline Fri Dec 12
- [x] **Dec 10 (Thu)** — Replied to Nilay weekly update ✅ — acknowledged 74% finding, confirmed access chase
- [x] **Dec 10 (Thu)** — REPORT.md for Dec 7–10 written + pushed ✅ — TanmaySangam18/humanitarians-youtube
- [x] **Dec 10 (Thu)** — REPORT.md corrected ✅ — 6/11 (not 7/12), Asavari = resigned
- [ ] **Dec 10 (Thu)** — Send consolidated email to Nik (5 items: PR #409 + PR #93 + Nilay access + PR #16 + Asavari resigned)
- [ ] **Dec 11 (Fri)** — PM Weekly Report to Nik — just the GitHub link to REPORT.md
- [x] **Dec 11 (Fri)** — Reply to Keya — publishing workflow expectations ✅ sent Dec 21 (late)
- [x] **Dec 11 (Fri)** — Reply to Muskan — medical accommodation ✅ sent Dec 21 (late)
- [x] **Dec 11 (Fri)** — Reply to Sanjana — confirm Milestone 1 demo scheduling ✅ sent Dec 21 (late)
- [ ] **Dec 14** — Onboarding email to 10 incoming contributors (Akshay, Jainil, Vikhyat, Likhith, Keya, Anant, Gomathy, Boopesh, Usha, Sanjiv)
- [ ] **Weekly team meeting** — calendar invite 3 weeks overdue. Simba explicitly asked.
- [x] **Dec 21** — SmartRecruiters ATS scraper built + PR #12 opened to nikbearbrown/80-Days-to-Stay ✅

**Frictional PM Week 1 Compliance (Dec 7–10):**
| Contributor | Report | Links | Slides | Frictional Log |
|---|---|---|---|---|
| Anjana Nambiar | ✅ | ✅ All open | ✅ | ✅ |
| Sanjana Alapati | ✅ | ✅ | ✅ | ✅ |
| Simba Chinombe | ✅ | ✅ | ✅ | ✅ |
| Nilay Raut | ✅ | ✅ (PR branch) | ✅ (PR branch) | ✅ (PR branch) |
| Uday Sonawane | ✅ | ⚠️ Drive links | ⚠️ unverified | ⚠️ unverified |
| Muskan Khandelwal | ✅ | ✅ | ⚠️ unverified | ⚠️ unverified |
| Keya Goswami | ✅ (joins Dec 14) | ✅ | ✅ | ✅ |
| Mohan Krishna | ❌ | ❌ | ❌ | ❌ |
| Tanmay V. Kulkarni | ❌ | ❌ | ❌ | ❌ |
| Om Mali | ❌ | ❌ | ❌ | ❌ |
| Asavari Shejwal | ❌ | ❌ | ❌ | ❌ |
| Abisha | ❌ | ❌ | ❌ | ❌ |

---

## Contributors (as of Dec 10, 2026)

| Name | Project | Email | Status |
|------|---------|-------|--------|
| Sanjana Alapati | Reallocation Engine / Job Liveness | sanjanaalapati02@gmail.com | ✅ Active. Milestone 1 merged Dec 8. PR #93 awaiting Nik merge. |
| Abisha | AI Jobs Platform / Analytics | yadukoot.a@northeastern.edu | 🔴 Silent 23+ days. She is Nik's TA (confirmed by Sanjana Dec 6). Sanjana forwarded Dec 6 message. Direct email sent Dec 10. New deadline: Fri Dec 12. |
| Mohan Krishna Thiriveedhi | Agents — Project Ledger | mohankrishnathiriveedhi27@gmail.com | ⚠️ No report Dec 7–10. Asked for call Dec 10. Drive links unverified. Agreement 11/01/2026–01/31/2027. |
| Simba Chinombe | Mycroft — Adaptive Model Routing | schinomb@mail.yu.edu | ✅ Active. Frictional PM Week 1 fully compliant. Asked about Mycroft meeting. |
| Asavari Shejwal | Mycroft — SEC Filings Agent | shejwal.a@northeastern.edu | ⬜ RESIGNED Dec 6. Uploaded final frictional PMs + GitHub links. Joined another org. Asking HR for relieving letter. |
| Anjana Nambiar | Mycroft — ECIS System | anjanasasinambiar@gmail.com | ✅ Active. Frictional PM Week 1 fully compliant. RL model, 3 AI benchmarks, portfolio sim. |
| Uday Sonawane | Mycroft — Adaptive Learning | unknown | ⚠️ Submitted Week 1. Drive links — not verified public. PRs #554 + #555. |
| Tanmay Vivek Kulkarni | Mycroft — Financial Services Recipes | kulkarnitanmay9802@gmail.com | ❌ No update Frictional PM Week 1. No explanation. |
| Om Mali | Mycroft | malion9393@gmail.com | ⚠️ Dec 1–6 submitted (21 hrs, PR #522). Dec 7–10 folder missing. Email sent Dec 10. GitHub: maliom939. Active since Jul 2026. |
| Nilay Raut | Agents — Hallucination Verification (LLM/RAG) | (via GitHub: NilayRaut) | ✅ Active. Week 1 compliant (on PR branch). No push access — emailed Nik Dec 9, Tanmay CC'd. GitHub: NilayRaut. |
| Muskan Khandelwal | Madison — Vendor Intelligence Platform | unknown | ✅ Active. Medical travel. Week 1 submitted. Slides/frictional on fellows folder (unverified). |
| **Keya Goswami (joining Dec 14)** | Publishing Workflow Testing | keyagoswami2024@gmail.com | ✅ Proactive check-in Dec 9. Fellows folder live, weeks 7–9 merged. |
| **Akshay Chavan (joining Dec 14)** | Publishing Notifications | unknown | — Sanjana Rao handoff |
| **Jainil Shah (joining Dec 14)** | Publishing Notifications | unknown | — Sanjana Rao handoff |
| **Vikhyat Raghumanda (joining Dec 14)** | Upload + Format Checks | unknown | — Sanjana Rao handoff |
| **Likhith Reddy (joining Dec 14)** | Upload + Format Checks | unknown | — Sanjana Rao handoff |
| **Anant Soni (joining Dec 14)** | RL Environments | unknown | — Sanjana Rao handoff |
| **Gomathy Selvamuthiah (joining Dec 14)** | Mycroft | unknown | — Sanjana Rao handoff |
| **Boopesh Mohanraj (joining Dec 14)** | AI + Finance | unknown | — Sanjana Rao handoff |
| **Usha Sharma (joining Dec 14)** | ESG Research + RAMAN Video | unknown | — Sanjana Rao handoff |
| **Sanjiv MC (joining Dec 14)** | AI+1 | unknown | — Sanjana Rao handoff |

---

## Nik's Feedback on Foundly Hire (Oct 29, 2026)

Nik liked the "proof over résumé" instinct but rejected the in-browser challenge approach for three reasons:

1. **AI solves those tasks in seconds** — a completed challenge proves code ran, not who wrote it
2. **The founder never asked for it** — unsolicited proof formats can land poorly
3. **Cohort problem** — if many students cold-email the same 80 Days companies with the same format, the contacts get burned fast

**His counter-proposal — three steps:**
1. Read the JD: is it a *stack hire* (need someone productive in specific tools immediately) or a *problem hire* (need someone who's thought hard about their problem)? Most are a weighted mix.
2. For every application: reorder/reframe what the student already has — repos, READMEs, pinned projects. Same as moving skills higher on a résumé.
3. For roles they really want: recommend extending an existing project toward the company's stack or problem — dated commit, new branch, labeled as new work.

**Outreach format he wants:** "I extended my X to handle your Y, here's the branch" — specific, falsifiable, readable in 5 minutes.

**What carries over from Foundly:** JD ingestion + student-to-role matching logic.
**What to drop:** in-browser execution, proof page.

**His ask:** send a short write-up on step 1 (classification) and the matching, then figure out together how it connects to 80 Days.

---

## Build-to-Apply — New Concept (Nov 1, 2026)

The pipeline that came out of Nik's feedback + Tanmay's insight about GitHub detection.

**The key insight:** the output of matching isn't a document — it's a spec. The student gets told exactly what to extend and why it matters to this company. Then 80 Days detects the push and generates the outreach automatically.

**Full flow:**
```
80 Days surfaces funded startup + open role
        ↓
JD classifier: stack hire or problem hire? (weighted)
        ↓
Match against student's existing GitHub repos
        ↓
Generate specific extension spec: "extend YOUR repo X toward THEIR problem Y"
        ↓
Student builds it, pushes a branch to GitHub
        ↓
80 Days detects the push (webhook/polling)
        ↓
Auto-generates outreach: "I extended X to handle Y — branch link"
        ↓
Founder contact from email scraper → student reviews → sends
```

**Why this is new:** No platform does this. The repo's existing commit history shows the student built the foundation. The new dated branch shows they extended it toward this specific company. The email is falsifiable in 5 minutes.

**Gamification layer (optional):** Students on 80 Days competing to be the first to push a meaningful extension for a given company's open role — daily ranked challenges per domain. Adds urgency, surfaces the most motivated candidates. Based on research into campus daily-challenge platforms (CampusOrbit, Quizzr) that show this model drives engagement.

**What each project contributes:**
| Project | Contribution |
|---|---|
| 80 Days | Company list, ATS scrapers, email scraper for founder contacts |
| Foundly Hire | JD ingestion, student profiles, matching logic |
| competitor.inc | AI spec generation — exactly what to build and why |

**New work needed (the glue):**
- JD classifier (stack vs. problem, weighted scoring)
- GitHub push detector (webhook or polling on student's fork)
- Outreach generator (company + JD + branch → specific cold email)
- Student dashboard (matched companies, extension specs, push status, outreach drafts)

---

## Write-up to Send Nik (drafted Nov 1, 2026)

**To:** nikbearbrown@gmail.com
**Subject:** Re: step 1 write-up — classification, matching, and the loop

---

Hi Nik,

Here's the write-up.

**Step 1: classifying the JD**

I'd score the requirements section — not the job title — on two signals:

*Stack weight* — named tools or versions ("proficient in Go", "experience with dbt", "3 years Kubernetes"), speed language ("hit the ground running", "immediate ramp"), checklist-style requirements. The implicit bar: can you be productive in our environment next sprint?

*Problem weight* — domain framing ("worked on payments at scale", "understands cold-start in recommendation systems"), outcome language ("built X that handled Y load"), requirements that describe a challenge more than a tool. The implicit bar: have you already thought hard about our problem?

I'd count signal phrases per category, weight by position (requirements section > intro > title), and default to 60/40 problem-heavy for early-stage funded startups. They're usually small enough that someone who knows the domain can pick up the stack — unless the JD explicitly names a toolchain and asks for speed, in which case I'd flip it.

**The matching**

For each student-role pair:

1. Pull their GitHub repos — pinned first, then active in the last 90 days
2. Extract stack from repo metadata (languages, `package.json`, `requirements.txt`, imports)
3. Extract problem domain from README and project description — keyword match against the JD's domain terms
4. Score each repo: stack match × stack weight + problem match × problem weight
5. Surface the top repo and generate a specific extension recommendation

Specific means: not "add Python" but "your inventory tracker already handles real-time state — a module that flags reorder thresholds against their supplier lead time data would speak directly to what they're solving." Generic extensions are indistinguishable from generic cover letters.

**The loop — how it connects to 80 Days**

The output of the matching isn't a document. It's a spec. The student gets told exactly what to build and why it matters to this company.

Then:

1. Student builds the extension, pushes a branch
2. 80 Days polls or webhooks for the push — detects new dated commits on a new branch
3. Auto-generates the outreach: "I extended [repo] to handle [JD-specific thing] — here's the branch"
4. Student reviews and sends — founder contact already comes from the email scraper

The email is falsifiable in 5 minutes. The founder can read the branch. It's specific to their JD, their problem, their stack. The repo's existing commit history shows the student built the foundation — the new branch shows they extended it toward this company. It doesn't read like a cohort.

**One more thing**

While researching adjacent tools I came across platforms that run daily subject-specific challenges across a campus — students compete, leaderboard updates daily, urgency is built in. There's a version of that here: students on 80 Days competing to be the first to push a meaningful extension for a given company's open role. Adds urgency, surfaces the most motivated candidates, gives companies a reason to pay attention to who built first. Worth discussing if the core pipeline makes sense to you first.

Happy to prototype the classifier this week.

Tanmay

---

## PM Routine (established Nov 11, 2026)

### Weekly Schedule

| Day | Action |
|-----|--------|
| **Monday** | Send Contributor Update Request to all team members |
| **Wednesday EOD** | Contributors must reply with updates |
| **Thursday** | Compile team report + write own Frictional Log |
| **Friday** | Send PM Weekly Report to Nik + push code to GitHub |
| **Sat/Sun** | Post 2 Brutalist videos |

### Document Templates

**1. Contributor Update Request (send every Monday)**
> Subject: Weekly Update — Jobs/Agents Team [Week of Nov XX]
>
> Please reply by Wednesday EOD with:
> 1. What I shipped this week (specific outputs — PRs, scripts, commits, docs)
> 2. What didn't work (honest account)
> 3. What I'm working on next
> 4. Blockers (anything you need from me or Nik)
> 5. Brutalist videos posted — links to both
> 6. Frictional log posted — yes/no
> 7. Code pushed to project repo — yes/no + link
>
> Keep it under 200 words. I compile this into a team report for Nik every Friday.

**2. PM Weekly Report to Nik (send every Friday)**
> Subject: PM Weekly Report — Jobs & Agents — Week of [DATE]
>
> Team status:
> | Contributor | Project | Shipped | Blocked |
>
> My work this week: [what Tanmay personally shipped]
> Blockers that need you: [anything requiring Nik]
> Next week focus: [1-2 lines]
>
> Frictional log: [link] | Videos: [link 1] [link 2]

**3. Frictional Log (personal, write Thursday, post weekly)**
> Week of [DATE]
> What I did: [bullets]
> What didn't work: [honest account]
> What I learned: [1-2 sentences]
> Next week intent: [priorities]

---

## Fellows Page Requirements (humanitarians.ai/fellows — check daily)

> **Source:** https://www.humanitarians.ai/fellows — last reviewed Nov 21, 2026
> **Fellows repo:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows
> ⚠️ Tanmay's folder in PR #409 — awaiting Nik merge

### Every Fellow Must Deliver Weekly (including you as PM)
| Deliverable | Standard |
|-------------|----------|
| **Hours** | 20+ hrs/week, dated records. Never a week missing. |
| **Brutalist Videos** | 2/week — one STEM/AI topic, one progress update on that week's work. Must be posted with a **direct open link** (anyone with link can view — no Drive login walls). |
| **Frictional Log** | Dated entry in `FRICTIONAL.md` per work folder touched. 5 elements: date/subject, what was attempted, where resistance hit, Claude/collaborator contributions, current understanding + unknowns |
| **Code commits** | Push as work progresses — no batch uploads at period end |
| **Weekly team meeting** | Meet with team at least once a week. Come prepared to present that week's work. |
| **Weekly slides deck** | ⚠️ **Starting Dec 1, 2026** — upload `slides.html` to your fellows folder each week. File must be named `slides.html`. Confirmed by Nik email Nov 20 + fellows page. |

### Renewal — What Contributors Must Submit (you receive CC, verify before signing)
1. Name, project, agreement end date, reporting period, requested renewal dates
2. 2–3 completed results with personal contribution + artifact links
3. Actual hours/week — flag any week below 20 hrs or missing records
4. Direct links to each required video, dated log entry, commits/PRs
5. Research/project plan with specific deliverables + target dates
6. Unresolved issues

**Send Monday–Wednesday only. Request minimum 7 days before end date. Never backdate.**

### Your PM Responsibilities (from fellows page)
- CC on every renewal request → review and sign
- Confirm authorship order on papers (with fellow, before drafting)
- Provide supervision evidence / feedback documentation
- Weekly reporting point of contact for all contributors

### Compliance Tracker (audit weekly — Fri before you write your report)

| Contributor | 20 hrs/wk | 2 videos/wk | Frictional log | Code commits | Agreement ends |
|-------------|-----------|-------------|----------------|--------------|----------------|
| Sanjana Alapati | ⬜ unverified | ✅ 2 videos this week (Job Liveness + AI Jobs Reliable Data, full + short) | ✅ filed | ✅ PR #93 on the-reallocation-engine | unknown — ask |
| Abisha | ⬜ | ⬜ | ⬜ | ⬜ | unknown — no reply yet |
| Mohan Krishna Thiriveedhi | ✅ 182 hrs over 7 weeks (avg 26/wk, above req) | ⚠️ 7 videos in Drive, no public links shared | ✅ dated FRICTIONAL.md entries in fellows folder | ✅ fellows folder in humanitarians-youtube | 11/01/2026 – 01/31/2027. ⚠️ README lists PM as Nina Harris — needs correction to Tanmay Sangam |
| Simba Chinombe | ⬜ | ✅ 2 videos this week (STEM + weekly progress) | ✅ filed | ✅ FINDINGS.md + RUN_LOG.md updated, 238 tests passing | unknown — ask |
| Asavari Shejwal | ⬜ gap since Oct 31 | ⬜ videos made but NOT uploaded | ⬜ gap since Oct 31 | ✅ PR on feature/sec-filings-metrics-agent | renewal pending — remediation due Fri Nov 20 |

> Last audit: **Wed Nov 18 (partial)**. Sanjana ✅ Simba ✅. Abisha, Mohan, Asavari — no Wed EOD reply. Asavari has compliance gap since Oct 31 — remediation due Fri Nov 20. Full audit Thu Nov 19.

> Fill this in every Thursday before writing the PM report. Flag any ⬜ to the contributor on Monday.

---

## Tanmay's Own Renewal — HARD DEADLINE MON NOV 23

> Agreement ends: **Nov 30, 2026** | Must request by: **Mon Nov 23** (7-day rule, Mon–Wed window only)

### Exact email format (from humanitarians.ai/fellows)

**To:** hr@humanitarians.ai; bear@humanitarians.ai
**CC:** nikbearbrown@gmail.com
**Subject:** `Fellowship renewal — Durga Sai Tanmay Sangam — PM Agents & Jobs — Nov 30 2026 to Jan 31 2027`

Body must include:
1. **Request** — renewal dates, current end date, reporting period
2. **Completed** — 2–3 results with personal contribution + direct evidence link each
3. **Hours status** — 20+ hrs/week documented, flag any week under 20 hrs
4. **Degree relevance + supervision** — how work relates to degree, supervisor feedback
5. **Authorization** — OPT, EAD dates, current agreement dates
6. **Next period** — deliverable + target date
7. **Outstanding issues** — missing evidence or "None"
8. **Weekly evidence index table** — one row per week (see below)

Plus: **direct GitHub link to Markdown renewal report** saved in `fellows/tanmay-s/RENEWAL-NOV-2026.md`

> ⚠️ "Professor Bear is very busy and will not hunt through folders, playlists, or previous messages. Make evidence one click away."

### Weekly evidence index (fill before drafting renewal)

| Week | Actual hours | STEM video | Progress video | Frictional log | Work evidence |
|------|-------------|-----------|----------------|----------------|---------------|
| Oct 12–18 | ⬜ | — | — | [link](https://github.com/TanmaySangam18/80-Days-to-Stay/blob/main/fellows/tanmay-s/2026-10-18-email-scraper/FRICTIONAL.md) | [Email scraper PR](https://github.com/nikbearbrown/80-Days-to-Stay/tree/main/ATS_Scripts/scrapers/email_scraper) |
| Oct 19–25 | ⬜ | — | — | — | — |
| Oct 26–Nov 1 | ⬜ | — | — | [link](https://github.com/TanmaySangam18/80-Days-to-Stay/blob/main/fellows/tanmay-s/2026-10-28-ashby-scraper/FRICTIONAL.md) | [Ashby PR](https://github.com/nikbearbrown/80-Days-to-Stay/tree/tanmay/feature-ashby-scraper) |
| Nov 2–8 | ⬜ | — | — | — | — |
| Nov 9–15 | ⬜ | — | — | [link](https://github.com/TanmaySangam18/humanitarians-youtube/blob/main/fellows/tanmay-s/2026-11-09-pm-role/FRICTIONAL.md) | [PM Dashboard](https://pm-dashboard-deploy.vercel.app) |
| Nov 16–22 | ⬜ | ⬜ POST THIS WEEKEND | ⬜ POST THIS WEEKEND | ⬜ write Thu | [PR #409](https://github.com/nikbearbrown/humanitarians-youtube/pull/409) |

> Fill ⬜ hours column with honest estimates. Flag any week under 20 hrs — Nik expects gaps to be disclosed, not hidden.

### Completed results to cite
1. **Email scraper** — Playwright-based, closes Issue #9, merged to main. 25% hit rate, 200–250 emails expected at scale.
2. **Ashby ATS scraper** — PR open `tanmay/feature-ashby-scraper`, public API, no auth, --resume flag.
3. **PM role — Agents & Jobs** — 5 contributors across Mycroft, Reallocation Engine, AI Jobs, 80 Days. Weekly cadence established. Dashboard: https://pm-dashboard-deploy.vercel.app. Endorsed Asavari's renewal. Resolved compliance gap (Asavari, Nov 18).

### What's still needed before sending (checklist)
- [ ] 2 Brutalist videos posted with open direct links — **this weekend**
- [ ] Hours estimates filled in table above — **this weekend**
- [ ] Markdown renewal report written + committed to `fellows/tanmay-s/` — **Sun night**
- [ ] PR #409 merged (or note the pending PR in the report) — **waiting on Nik**
- [ ] Send renewal email Monday Nov 23 morning

---

## OPT / Agreement Context

- Volunteer ID: **#311**
- Volunteer agreement active: **10/12/2026 – 11/30/2026**
- Welcome email received: Oct 20, 2026 from HR@Humanitarians.ai
- NOT STEM OPT qualifying — stops unemployment clock only
- Renewal must be requested by **Nov 16–17, 2026** (give HR 1 week buffer; hard deadline Nov 23)
- SEVIS updated: ✅ ACTIVE POSTCOMPLETION, 1 Employer logged
- DSO email: ✅ Resolved — SEVIS portal updated directly
- OPT SEVP contact info: "Humanitarians AI Human Resources" / HR@Humanitarians.ai

---

### Dec 11–21, 2026 — Catch-up

- [x] **Dec 21** — Replied to Nik: Friday office hours ✅ — acknowledged Fri 1 PM EST; missed Dec 18, attending this Friday; relaying pre-meeting report requirement to team
- [x] **Dec 21** — Replied to Akshay Chavan ✅ — acknowledged 14 videos + 2 Brutalist; confirmed slides.html required going forward; following up Vikhyat/Likhith log sheet blocker
- [x] **Dec 21** — Replied to Anjana Nambiar (Dec 13-19) ✅ — acknowledged backtesting + market-cap audit; flagged GNN/spillover coupling for FRICTIONAL.md
- [x] **Dec 21** — Replied to Sanjana Alapati ✅ — BIE validation milestone (51/51 tests, 3/3 human labels); scheduled walkthrough
- [x] **Dec 21** — Replied to Uday Sonawane ✅ — acknowledged PRs #628/#629; flagged Drive link public access check
- [x] **Dec 21** — Replied to Keya Goswami ✅ — clarified publishing workflow testing scope; repo access follow-up with Nik; Friday office hours as interim check-in
- [x] **Dec 21** — Replied to Nilay Raut (Dec 7-13) ✅ — acknowledged E' pilot + 74% finding; committed to video pre-approval; repo access follow-up with Nik
- [x] **Dec 21** — Replied to Nik: PM handoff ✅ — Shilpa/Dev/Dhruv confirmed as IACON/Optimus/RL co-PMs
- [x] **Dec 21** — Replied to Anjana Nambiar (Dec 7-11, delayed) ✅ — multi-task model + benchmarks; noted data leakage documentation
- [x] **Dec 21** — Followed up with Nik on Nilay repo access ✅ — GitHub username NilayRaut, still on PR branch
- [x] **Dec 21** — Replied to Muskan Khandelwal ✅ — acknowledged travel PDF; slides.html required; FRICTIONAL.md guidance during absence
- [x] **Dec 21** — Weekly team meeting set ✅ — Mondays 11 AM EST starting Dec 28. All-hands email sent to full team.

**Open as of Dec 21:**
- [ ] **PM Weekly Report to Nik** — overdue since Dec 11
- [ ] **Onboarding email to 10 incoming contributors** — overdue since Dec 14
- [x] **SmartRecruiters ATS scraper** — built Dec 21 ✅ — [PR #12](https://github.com/nikbearbrown/80-Days-to-Stay/pull/12) opened + bumped for review
- [ ] **PR #409** — tanmay-s folder STILL not merged to nikbearbrown/humanitarians-youtube main. Bump Nik.
- [ ] **PR #11 (Ashby scraper)** — bumped Dec 21, awaiting Nik review
- [ ] **PR #10 (Email scraper)** — bumped Dec 21, awaiting Nik review
- [ ] **Tanmay own REPORT.md + FRICTIONAL.md + slides.html for Dec 13-19** — not yet written
- [ ] **Jan 7** — Greenhouse + Lever scraper validation at scale
