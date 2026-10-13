# Naukri Profile Audit — Aman Nikumb

Source: your Naukri profile screenshots, read 2026-10-12 (tagged `NK` in the master profile)
Fact gate: [`../resume/master-profile.md`](../resume/master-profile.md)
Market context: [`../resume/job-search/2026-10-04-job-shortlist.md`](../resume/job-search/2026-10-04-job-shortlist.md)

> **Every score in this file is an estimate.** Naukri publishes no ranking formula and no profile-strength weights.
> The 100% completion ring on your profile counts filled-in fields; it doesn't measure whether those fields win
> searches. These scores are a structured judgement of the latter.

---

## How recruiters find you on Naukri — what's confirmed and what isn't

Recruiters search Naukri's candidate database, called **Resdex**. Most of what gets written about how it ranks is
guesswork, so this section separates what Naukri itself documents from what third parties claim.

### Confirmed by Naukri's own pages

| Mechanic | What Naukri says | What it means for you |
|---|---|---|
| **IT Search filters on minimum experience per skill** | "You can select upto 5 Skills in the IT Skills Section and select the minimum Experience for each skill." Searching the entire resume is an extra box the recruiter has to tick: "Search IT Skills in the Entire Resume also". [RecruiterZone](https://recruiterzone.naukri.com/experience-the-new-search-for-it-profiles) | Your **IT skills table is a filter**, not decoration. At "1 Year 0 Month" for everything, you fail any "Python ≥ 2 years" search, and Golang and AWS aren't in the table at all. |
| **Keyword search uses Any / All / Exclude and Boolean operators** | Explained in [Naukri's Resdex FAQ](https://www.naukri.com/faq/recruiter-resdex). | A recruiter typing `"web scraping" AND python` only finds you if those exact words are in your profile. |
| **Results depend on when you were last active** | "Result will appear basis the last active date selected." [Resdex FAQ](https://www.naukri.com/faq/recruiter-resdex) | Log in regularly during your search. A dormant account drops out of recency-filtered results. |
| **Experience and salary range filters** | Recruiters apply experience and salary filters on the results page. [RecruiterZone](https://recruiterzone.naukri.com/introducing-a-refreshed-resdex) | **Your salary field decides which searches you're in.** At ₹6.3L you're outside a "₹7–12L current salary" search. |
| **Notice-period search, including "serving notice"** | [RecruiterZone](https://recruiterzone.naukri.com/hire-faster-with-notice-period-search) | 1 month is inside the common "≤ 30 days" filter. Keep it accurate. |
| **Applications get an AI relevance score** | Built from "lakhs of applications" and recruiter actions. No weights are published. [RecruiterZone](https://recruiterzone.naukri.com/identify-relevant-applies-with-great-ease) | Even when you apply, your profile's match to the job description affects where you sit in the recruiter's list. |
| **"Block Companies" hides you from chosen employers, without a guarantee** | Naukri will "try its best" to hide you; you should add name variants. [Naukri FAQ](https://www.naukri.com/faq/job-seeker-search-i-do-not-want-my-current-employer-to-have-access-to-my-profile.-how-can-i-block-a-recruiter%3F) · [Naukri blog](https://www.naukri.com/blog/how-to-keep-job-search-confidential-on-naukri) | Block Engineo, in every spelling, before you make the profile stronger. |
| **Resume headline limit: 250 characters** | [Naukri blog](https://www.naukri.com/blog/resume-headline-examples-for-naukri) | The rewrite uses 215. |

### Not confirmed: treat as likely, not as fact

| Claim | Source | How this pack uses it |
|---|---|---|
| Ordinary keyword search reads only profile fields, not your uploaded resume | A search summary of a Naukri FAQ page that couldn't be re-fetched to verify. IT Search confirmably needs an extra tick to read the resume. | **Put every keyword in your profile fields anyway.** That's correct whether or not the resume is searched. |
| Recruiters filter on *expected* salary as well as current | Third-party blogs ([GoodSpace](https://goodspace.ai/blogs/how-to-make-your-naukri-profile-visible-to-recruiters-and-actually-get-calls-2026-guide), [Frontlines Media](https://frontlinesmedia.in/the-7-hacks-to-optimize-your-naukri-com-profile/)) | Expected salary is set to ₹14L, inside typical budgets, in case they do. |
| Recently updated profiles rank higher | Widely repeated by third parties; not documented by Naukri | Covered by the "last active" mechanic, which is confirmed. Small, genuine updates are cheap insurance. |
| Character limits for the summary and job description, and the key-skill count | Not published | The rewritten blocks are kept short. The editor will tell you if anything exceeds its limit. |

---

## What's already good

Keep these:
- **100% profile completeness.** Photo, verified phone and email.
- **Designation "Software Engineer - Data"** matches your confirmed title.
- **One Engineo entry from Nov 2024.** This is already the consistent setup.
- **1-month notice period**, inside the most common filter.
- **Updated 10 Oct 2026.** You're active.
- **The career profile classification is right:** IT Services & Consulting → Engineering - Software & QA →
  Software Development → Back End Developer.

**The problem is not completeness. It's that the fields are filled with the wrong things.**

---

## Field-by-field audit

| # | Field | What's there now | Problem | Severity |
|---|---|---|---|---|
| 1 | **Current salary** | ₹6,30,000 | Your pre-promotion figure. It puts you outside "₹7–12L" salary filters, and it's the number every offer will anchor to. | 🔴 Critical |
| 2 | **Resume headline** | "Backend Developer\|Experienced working with Python, Django, FastAPI & Design Patterns\|Proficient in technologies such as Django REST, RabbitMQ, Redis, API authentication & throttling, MongoDB, PostgreSQL\|Robust Software Development" | About a third of it is filler ("Experienced working with", "Proficient in technologies such as", "Robust Software Development"). No Web Scraping, no Golang, no AWS, no Playwright. Your two best-paying markets can't find you through your most-read line. | 🔴 Critical |
| 3 | **Projects** | ChatBot (Android/Kotlin/Firebase); Stock Market Learning App (Android) | Both point at mobile development. **HireBeacon, your strongest asset, is missing**, and so is XBRL. A recruiter opening your profile sees an Android developer. | 🔴 Critical |
| 4 | **Key skills** | 20 skills | Missing 20 terms you have evidence for: Web Scraping, REST API, Microservices, Backend Development, Data Extraction, Playwright, AWS, Golang, Elasticsearch, SQL, Browser Automation, ETL, PySpark, Databricks, Web Crawling, BeautifulSoup, Asynchronous Programming, Webhooks, Pytest, Git. "Ngnix" is misspelled, so it won't match a correct search. JMeter pulls QA recruiters. | 🟠 High |
| 5 | **IT skills** | 10 skills, all "1 Year 0 Month", all last used "2025", Python version "Python 13" | **This is the IT Search filter.** Every duration is understated: Python, FastAPI and Docker by about 10 months, the associate-role skills by about 4. Every "last used" is a year stale. Golang, AWS, Web Scraping, Playwright and Elasticsearch are absent. "Python 13" looks like a typo. | 🟠 High |
| 6 | **Employment: Neocraft internship** | Mobile / App Developer, Jul–Dec 2023 | "App Developer" is a searchable designation, so mobile-app recruiters find you for roles you don't want. It's on neither resume, which creates a mismatch. | 🟠 High |
| 7 | **Employment: Engineo text** | "1. Architected and developed a distributed microservice platform capable of processing high data volumes… 2. Engineered multi-tenant architecture…" (the rest was cut off behind "Read More") | "Architected" and "Engineered" overclaim at two years and invite a system-design grilling. "High data volumes" is unquantified. The visible part misses AWS, Kasada/Akamai, Golang, Playwright and Databricks. The truncated remainder couldn't be audited; the rewrite replaces all of it. | 🟠 High |
| 8 | **Profile summary** | "A passionate Software Engineer with experience in Python, Django, Fast API, Application Development, Web Crawling, Requests, Beautiful Soup, RabbitMQ, Celery, Redis, JMeter, DevOps(Docker, Docker-Compose), System Design, API Integration, VS Code, and Postman and automation tool such a…" | Opens with "passionate". It's a tool list, not a capability statement, with VS Code and Postman listed as skills. No numbers, no projects, no cloud. Same problems the LinkedIn audit found in your About section. | 🟡 Medium |
| 9 | **Accomplishments** | LinkedIn link; Java Masterclass certificate | No GitHub, no hirebeacon.in, no work sample, so a recruiter has no one-click proof. The Java certificate pulls Java recruiters. | 🟡 Medium |
| 10 | **Career profile** | Preferred roles include "Associate Software Engineer"; locations include Pune, Ahmedabad, Jaipur, Indore | "Associate" signals you'd take a step down and pulls in junior budgets. The four extra cities generate calls for roles outside the NCR + remote scope you chose. | 🟡 Medium |
| 11 | **Resume file** | `Aman_Nikumb_Resume.pdf`, uploaded 10 Oct | The tagline letter-spacing made resume-parsing software read "Ba c k e n d E ng i n e e r". **Fixed and rebuilt 2026-10-12**; it needs re-uploading. | 🟡 Medium |
| 12 | **Education** | B.Tech, no grade | GPA 8.54 is verified and missing. A blank grade reads as "below the cutoff" to recruiters who filter on it. | 🟢 Low |

---

## The results-card test

In Resdex results, each candidate appears as a compact card. Naukri doesn't publish the exact layout. Recruiter
descriptions consistently put designation and company, experience, salary, location, notice period, key skills and
the resume headline on it. The recruiter decides from that card whether to open your profile.

| Card element | Today | After the rewrite |
|---|---|---|
| Designation | Software Engineer - Data ✓ | Same ✓ |
| Experience | 2 Years ✓ | Same ✓ |
| Salary | **₹6.3L**: below most target bands, and a low anchor | **₹7.5L**: the true figure |
| Notice | 1 Month ✓ | Same ✓ |
| Location | Gurugram ✓ | Same ✓ |
| First key skills | LLM API Integration, Design Patterns, Solid Principles, MongoDB, JMeter Load Testing… | **Python, Web Scraping, FastAPI, Django, REST API, Microservices, Backend Development, Data Extraction…** |
| Headline | "Backend Developer\|Experienced working with Python, Django, FastAPI & Design Patterns…" | "Python Backend Developer \| FastAPI, Django, REST APIs, Microservices \| Web Scraping & Data Extraction (Playwright) \| AWS, PostgreSQL, Celery, RabbitMQ, Redis \| Golang \| Promoted to Software Engineer - Data, Apr 2026" |

**Your first five key skills are the weakest part of the card today.** The first skill a recruiter sees is "LLM API
Integration", then two software-design concepts, then a database, then a load-testing tool. Nothing in the first
five says what you build.

---

## Recruiter persona test

### Persona 1: NCR HR filling a Python backend role, budget ₹12–18L
**Their search:** `Python AND (Django OR FastAPI)`, 2–4 years, current salary ₹7–12L, notice ≤ 30 days, Gurugram/Delhi NCR.

1. **Found today?** No. **The salary filter excludes you at ₹6.3L**, even though every keyword matches.
2. **If found, would they open the profile?** Probably. Python, Django and FastAPI are visible.
3. **What creates doubt:** two Android projects, a mobile-app internship, no cloud, a generic headline.
4. **Highest-impact single change:** correct the salary to ₹7.5L. It's a one-field fix that restores eligibility.

### Persona 2: hiring manager for a scraping / data-extraction role (GobbleCube, YipitData, Forage AI type)
**Their search:** `"web scraping" OR crawler OR playwright OR selenium`, plus Python, 1–4 years.

1. **Found today?** Almost certainly not. "Web Crawling" appears once, deep in a truncated summary. Web Scraping, Playwright and Selenium appear nowhere in your profile fields.
2. **If found?** Kasada and Akamai, your strongest credential, appear nowhere on the profile.
3. **Highest-impact single change:** add Web Scraping and Playwright to key skills and the headline, and add HireBeacon as a project.

### Persona 3: consultancy / staffing recruiter mass-sourcing Python profiles
**Their search:** IT Search, Python ≥ 2 years AND Django ≥ 1 year, notice ≤ 30 days.

1. **Found today?** No. Your IT skills say Python = 1 Year 0 Month.
2. **After the rewrite?** You're found for "Python ≥ 1 year" searches. You're still not found for "≥ 2 years" until Dec 2026, because the honest figure is 1 year 10 months.
3. **Highest-impact single change:** correct the IT skills table now, and set a reminder to update it in Dec 2026.

---

# §1 — Executive diagnosis

| Dimension | Today | After rewrite | Reasoning |
|---|---|---|---|
| Keyword discoverability | **35** | **85** | Python, Django and FastAPI are strong today; scraping, Golang, AWS, data and Playwright are absent. |
| Filter eligibility (salary, experience, IT skills) | **30** | **75** | The salary field and IT-skill durations exclude you from searches you qualify for. "≥ 2 yrs" IT searches stay closed until Dec 2026. |
| Results-card appeal | **40** | **80** | Weak first five skills and a filler headline become a front-loaded title, experience and stack. |
| Credibility and proof | **20** | **80** | Android projects become a live platform, a repo with 135 tests, and verified numbers. |
| Positioning | **35** | **80** | Backend + mobile signals become backend + scraping, consistent with both resumes. |
| Consistency with resume and LinkedIn | **45** | **85** | Removes the internship mismatch and the salary drift. LinkedIn still needs its own pack applied. |
| Completeness | **100** | **100** | Already complete. Completeness was never the issue. |

## **Overall: about 40 / 100 today → about 82 / 100 after the rewrite — estimates**

**Honest summary:** your Naukri profile is complete but aimed at the wrong job. It presents a Django developer with
an Android past. The work that makes you distinctive — extraction against Kasada and Akamai, a live crawler over
4,959 sources, Golang, AWS — isn't on it. And the one field that controls the most filters, salary, shows a figure
from before your promotion.

---

# §2 — The ten biggest problems, ranked

| # | Problem | Why it ranks here |
|---|---|---|
| 1 | **Salary shows ₹6.3L, not ₹7.5L** | It controls salary-filtered searches *and* anchors every offer. One field, two separate costs. |
| 2 | **No web scraping anywhere searchable** | Your most differentiated skill and best-fit role family are invisible to every scraping recruiter. |
| 3 | **Projects show two Android apps; HireBeacon is missing** | The section a recruiter opens to judge real work points at the wrong discipline. |
| 4 | **IT skills understate every duration and omit Golang and AWS** | Confirmed filter. Every IT Search with a minimum experience works against you. |
| 5 | **The headline is a third filler** | It's on the results card, so it's the most-read line you own. |
| 6 | **The first five key skills don't say what you build** | Also on the results card. "LLM API Integration, Design Patterns, Solid Principles" doesn't describe a backend or scraping engineer. |
| 7 | **The mobile-app internship is listed** | It draws irrelevant recruiter calls and creates a mismatch with your resume. |
| 8 | **Golang and AWS are absent from every field** | Two words that open Safe Security, Wobot, TBO and Paytm-type roles, plus most cloud-filtered backend searches. |
| 9 | **The employment text overclaims and underclaims at once** | "Architected" invites a hard interview, while AWS, Kasada/Akamai and Databricks are missing. |
| 10 | **The career profile invites the wrong calls** | "Associate Software Engineer" and four non-NCR cities. |

---

# §3 — The ten biggest opportunities, ranked by expected impact

| # | Opportunity | Effect | Effort |
|---|---|---|---|
| 1 | Correct salary to ₹7,50,000 | Restores salary-filter eligibility; fixes the negotiation anchor | 1 min |
| 2 | Paste the new headline and reorder key skills | Fixes the results card and adds scraping, Golang, AWS and Playwright to search | 10 min |
| 3 | Replace the Android projects with HireBeacon and XBRL | One-click proof; credibility jumps | 15 min |
| 4 | Rebuild the IT skills table from the honest ledger | Re-enters IT Search at "≥ 1 year"; adds Web Scraping, Data Extraction, Golang, AWS, Elasticsearch | 10 min |
| 5 | Replace the employment text | AWS, Kasada/Akamai, Golang, Databricks, the multi-tenant work and both verified metrics become searchable | 5 min |
| 6 | Delete the Neocraft internship | Stops mobile-app calls; matches your resumes | 1 min |
| 7 | Rewrite the summary | Converts recruiters who open your profile | 5 min |
| 8 | Add GitHub, LeetCode, HackerRank and the three work samples; swap the certifications | Proof links and on-positioning certificates | 10 min |
| 9 | Fix career profile roles and locations, and set expected salary | Fewer wrong calls; budget-compatible | 5 min |
| 10 | Re-upload the rebuilt resume; add GPA 8.54 | The title becomes parseable; the profile refreshes | 3 min |

**Total: about 65 minutes.** Every item rewrites work you've already done. None requires a new achievement.

---

**Next:** [`02-profile-copy.md`](02-profile-copy.md) has the copy-paste replacement for every field.
