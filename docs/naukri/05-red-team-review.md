# Red-Team Review

An adversarial pass against this pack and the outreach templates. An independent reviewer played two roles: **a
Gurugram recruiter screening 300+ Naukri profiles a week for ₹12–18L Python backend roles**, and **a scraping hiring
manager who will probe every claim in the interview**. It checked every line against
[`../resume/master-profile.md`](../resume/master-profile.md), your resume source, and the LinkedIn pack's own
red-team guardrails.

It returned **24 findings**. Each is fixed below, or accepted with a reason, or left as an **open item** that only you
can answer. The copy in `01`–`04` and in
[`outreach-templates.md`](../resume/job-search/outreach-templates.md) is the revised version.

---

## 🔴 Open items: only you can settle these

| # | Question | Why it matters | Until you answer |
|---|---|---|---|
| 1 | **Did you join Engineo in Nov 2024 as Associate Technical Consultant (LinkedIn) or as Associate Software Engineer – Data (both resumes)?** | Naukri attaches your resume and links your LinkedIn, so a recruiter is one click from seeing two different start dates. This has been open since the LinkedIn pack. | [`04`](04-activity-plan.md) puts it at **Day-0 step 1**. Apply only LinkedIn Role 1 (Apr 2026 – Present) until the dates agree. |
| 2 | **Did the hotel-site extraction really involve "session and fingerprint handling, and adaptive request pacing"?** | Your resume and the LinkedIn copy say so; your master profile doesn't. It's the first line a scraping manager will probe. "Fingerprint handling" can also read as evasion. | The Naukri copy uses only the recorded wording. If it's true, tell me and I'll record it. If not, the resume and LinkedIn lines should lose it too. |
| 3 | **Does HireBeacon use Playwright?** | Your resume's HireBeacon stack lists it; the master profile describes HTTP-only crawling of undocumented APIs. | Left off HireBeacon on Naukri. Confirm it, or it should come off the resume too. |
| 4 | **Durations:** when did your associate-role AWS work (S3, OpenSearch) start? Did your early Databricks work use PySpark? Have you used Playwright at work since March 2026? | These set your IT-skills values, which IT Search filters on. | Set to the conservative values: AWS, PySpark and Databricks at 6 months; Playwright at 1 year 4 months. |
| 5 | **Can you produce all three resume certificates** (Django Developer, Build REST APIs with FastAPI, 100 Days of Code)? **Is `linkedin.com/in/aman-nikumb` free to claim?** | Naukri and your resume should list the same certificates. Your resume *displays* the short LinkedIn URL. | Naukri lists the resume's three certificates, verified first. Claim the URL on Day 0; if it's taken, I'll change the resume's display text. |

---

## What the review found, and what changed

### High severity: all fixed

| # | Finding | Fix |
|---|---|---|
| 1 | The answer bank said "Software Engineer – Data **since Nov 2024**". You've held that title since **Apr 2026**. This would fail a background check against your designation history. | Now: "2 years at Engineo (since Nov 2024). Software Engineer – Data since April 2026, promoted from Associate." The same fix went into the referral message. |
| 2 | **The IT-skills ledger inflated eight skills by about 6 months.** Django, DRF, Celery, RabbitMQ, Redis, MongoDB, BeautifulSoup and Playwright are evidenced only up to Mar 2026, so 1 yr 4 m, not 1 yr 10 m. A weekly "add a month to everything" rule would have compounded it. | Durations split three ways: both roles, associate role only, current role only. Months are added once a month, and only for skills in use. PostgreSQL counts paid work only (1 yr 4 m). Elasticsearch counts the current role; OpenSearch is listed separately. |
| 3 | **Golang was overstated.** The summary said "2 years … in Python and Golang" while the IT-skills table on the same page shows 6 months. The LinkedIn connection note and the top-choice message said "I build production scrapers in Python and Go". That ties Go to scraping and breaks the LinkedIn red-team guardrail that Go is a standalone usage claim. | Go is now always its own clause ("I have also written backend services in Golang"). It sits at key skill 12, not in the top five, and gets its own headline segment rather than "Python & Golang". The outreach messages were rewritten. |
| 4 | **The Day-0 order would have exposed the date conflict.** Re-uploading the resume (Nov 2024) and applying LinkedIn Roles 2–3 (Dec 2024 plus an ERP role) put two different start dates one click apart. | Day-0 step 1 now settles the date first; LinkedIn Roles 2–3 wait until the documents agree. |
| 5 | **Playwright was attached to work the record doesn't connect it to**: the framework upgrade ("with Playwright") and HireBeacon. | Removed from both. Playwright stays where it's recorded: the associate-role extraction platform. Open item 3. |
| 6 | **The Kasada/Akamai line had a technique clause with no master-profile source**, plus "Build" (present tense) and "websites" without "hotel". | Uses the recorded wording: "Built data-extraction (web scraping) services for hotel websites fronted by…". Open item 2. |

### Medium severity: all fixed

| # | Finding | Fix |
|---|---|---|
| 7 | The employment text buried both employer metrics at items 8–9, told you to cut them first if space ran short, and mixed periods and tenses. | Grouped into **Since April 2026 / Before April 2026 / Also at Engineo**, split at the one undisputed date. The metrics are protected: merge items 3 and 5 first, never cut 6 and 7. |
| 8 | Web Scraping, your differentiator, wasn't in the IT skills table, the one documented filter. | Added Web Scraping, Data Extraction and REST API to IT skills (1 yr 10 m), and "web scraping" to the summary and employment text. |
| 9 | The headline spent its first 34 characters repeating the designation and experience already shown next to your name. | Now opens "Python Backend Developer", gives Golang its own segment, and closes with the promotion (215 characters). |
| 10 | The summary put every number after Naukri's "Read More" cut. | It now opens with the promotion, 70%, 40%+ and AWS (996 characters). |
| 11 | Present tense for finished work, and two systems merged into one sentence. | Tense now follows the record, and systems are kept separate. |
| 12 | **69,318 was already out of date.** hirebeacon.in showed 70,467 on 12 Oct. | All prose now says "about 70,000"; the master profile records both readings. Re-check before each batch of sends. |
| 13 | "Selenium" is weakly evidenced (SeleniumBase, from an old list) and on Naukri it's mainly a QA keyword. | Replaced with Browser Automation. |
| 14 | "Tier A" was used for the ₹16–18L list, but your shortlist's Tier A includes TravClan (posted ₹7–14L). | Now a rule: ₹16–18L where a role's band starts at ₹18L or more; never above a posted maximum. Applied in `02`, `04` and the shortlist's negotiation section. |
| 15 | Naukri and your resume would have listed different certificates. | Naukri lists the resume's three, after you verify them (open item 5). |
| 16 | Your resume displays `linkedin.com/in/aman-nikumb`, which isn't claimed yet. The link underneath is correct. | Day-0 step 5: claim it before re-uploading. |
| 23 | Verified material was missing. | Added Browser Automation, Asynchronous Programming and Webhooks as key skills; "for a US travel-domain client"; and 200+ LeetCode/HackerRank in the summary. |

### Low severity: fixed or accepted

| # | Finding | Outcome |
|---|---|---|
| 17 | XBRL "discrepancies **between regulators**": the 24,852 facts are SEC-only. | Fixed: "between sources". |
| 18 | Nginx's only evidence is the ERP role the profile doesn't describe. | Fixed: Nginx removed. Object Oriented Programming is kept and now recorded in the master profile as your own Naukri skill. |
| 19 | Project fields could look like moonlighting. | Fixed: details now open with "Personal project." A one-line answer is ready. "Part time" kept. |
| 20 | The cold email had no personalisation slot; one subject was too long and none named Gurugram; the 40% was credited to caching alone; GobbleCube's reason said "at scale". | All fixed. |
| 21 | Claims about how Naukri works were stated as fact without a source; search #8 was misscored. | Wording softened to match what's confirmed; #8 rescored to ✓ (Before is now 3 of 11). |
| 22 | Internal inconsistencies: Day-0 time, missing-skill counts, the 200+ claim, the "1.8" decimal. | Fixed. **Accepted:** total experience stays "2 Years". Naukri itself displays "Nov 2024 to Present (2 years)", and it's literally true from Nov 2026. That's different from rounding up a single skill's duration. |
| 24 | **Outside this pack:** resume wording that goes beyond the master profile. "Developed the in-house data-extraction framework" (the record says "worked on development of"); "ETL path … for client-facing search"; "Promoted from Associate Software Engineer" without "– Data". The LinkedIn headline also uses "Python & Golang". | **Not changed here.** These are resume and LinkedIn edits outside this pack's scope. Recommended next. |

---

## One finding caught while writing, before the review

**The employment text originally ended with "Started in November 2024 as Associate Technical Consultant…".**
That contradicts your resume, which dates Associate Software Engineer – Data from Nov 2024. It reopened exactly the
conflict the single-entry approach exists to avoid. **Removed before the review ran.**

---

## Checked and found sound

- Every number is from the verified set and attributed to the right project. The derived figures (87%, 17 months)
  are correct.
- No bypass, evade or circumvent wording. No "several", "increasingly" or "free tier". Nothing from the master
  profile's "not claimable" list.
- Your decisions are applied consistently across `02`, `04` and the outreach file: title, Nov 2024 entry, ₹7.5L,
  ₹14L, notice, removals and locations.
- The cold-email bodies contain no CTC or notice wording.
- The rebuilt resume parses as "AMAN NIKUMB / Backend Engineer | Data Extraction & Automation" with both
  extractors.

---

## Objections that still stand: prepare answers, don't edit

| Objection | Your answer |
|---|---|
| "Two years against a 3+ year requirement." | Promoted inside 17 months; end-to-end backend on AWS; two solo production systems. |
| "Your IT skills say Golang, 6 months." | True. "I've written Go services at work alongside Python; Python is where my depth is." Don't apply to Go-first roles. |
| "Explain the multi-tenant architecture." | Be ready with the tenancy model (shared or separate schema), how onboarding and authentication were scoped per tenant, and what you personally built. |
| "EKS — do you run clusters?" | Deployment-level only: you deployed to EKS, you don't administer clusters. |
| "Kasada and Akamai — what exactly did you do?" | The engineering problem and the compliance boundary: public data, terms of service, polite rate limits. Settle open item 2 before the interview. |
