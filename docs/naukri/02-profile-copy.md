# Copy-Paste Profile Content

Everything in a fenced block is ready to paste into Naukri **as-is**. Everything outside the blocks is explanation.

> This is the **post-red-team version**. [`05-red-team-review.md`](05-red-team-review.md) lists what the adversarial
> pass caught and which lines changed because of it.

**Rules that apply to every block:**
- **Use plain hyphens (`-`), not en-dashes (`–`).** Naukri already shows your designation as "Software Engineer - Data";
  matching it keeps search and display consistent.
- **Character counts are measured, not estimated.** Naukri's blog confirms only one limit: **resume headline, 250
  characters**. No official figure was found for the summary, job description or project details, so those blocks
  are kept short. If the editor rejects a block it will show the limit; trim as noted under each block.
- **Every fact comes from [`../resume/master-profile.md`](../resume/master-profile.md).** Where a figure depends on
  something only you know, it's marked **(confirm)** and set to the conservative value until you do.

---

## 1. Header (edit via the pencil next to your name)

| Field | Set to | Why |
|---|---|---|
| Current salary | **₹7,50,000** | ₹6,30,000 was your pre-promotion figure. Recruiters filter on this field, so a role searched at "₹7–12L current salary" misses you today. It's also the number every offer is anchored to. |
| Total experience | **2 Years** (unchanged) | Naukri itself displays your Engineo entry as "Nov 2024 to Present (2 years)". You reach two full years in Nov 2026. Keeping 2 years keeps you inside "2–5 yrs" filters. |
| Notice period | **1 Month** (unchanged) | True, and inside the common "≤ 30 days" filter. |
| Location | Gurugram (unchanged) | |

---

## 2. Resume headline

```
Python Backend Developer | FastAPI, Django, REST APIs, Microservices | Web Scraping & Data Extraction (Playwright) | AWS, PostgreSQL, Celery, RabbitMQ, Redis | Golang | Promoted to Software Engineer - Data, Apr 2026
```
**215 / 250 characters**

- **It opens with the role, not your designation.** "Software Engineer - Data" and "2 Years" already appear next to your name in search results, so the headline doesn't repeat them. It leads with the title recruiters search for most: *Python Backend Developer*.
- **Web scraping is the second claim.** It's your differentiator.
- **Golang gets its own short segment** instead of "Python & Golang", which would imply equal depth. You have about six months of Go against nearly two years of Python, and a Go-focused recruiter shouldn't be misled into a call you'd lose.
- **The promotion closes the line.** It's your best answer to "3+ years" filters.
- **Removed:** "Experienced working with", "Proficient in technologies such as", "Robust Software Development".

---

## 3. Key skills

Delete all 20 current skills, then add these **in this order**. Recruiters typically see the first few on the results
card, so the order matters.

```
Python
Web Scraping
FastAPI
Django
REST API
Microservices
Backend Development
Data Extraction
Playwright
AWS
PostgreSQL
Golang
Celery
RabbitMQ
Redis
MongoDB
Elasticsearch
SQL
Docker
Browser Automation
ETL
PySpark
Databricks
Django REST Framework
Web Crawling
BeautifulSoup
Asynchronous Programming
Webhooks
Pytest
Git
Pydantic
JWT
LLM API Integration
Docker Compose
Design Patterns
SOLID Principles
Swagger
Object Oriented Programming
```
**38 skills.** When Naukri's autocomplete offers a standard name (for example "Golang"), pick it. That's the form
recruiters are most likely to type or select.

| Change | Reason |
|---|---|
| **Added:** Web Scraping, REST API, Microservices, Backend Development, Data Extraction, Playwright, AWS, Golang, Elasticsearch, SQL, Browser Automation, ETL, PySpark, Databricks, Web Crawling, BeautifulSoup, Asynchronous Programming, Webhooks, Pytest, Git | Each is a term your target recruiters search for, and each is backed by recorded work. |
| **Golang at position 12, not in the top five** | It's real, but at about six months it shouldn't headline the card. |
| **Fixed:** "Fast API" → FastAPI · "Rabbitmq" → RabbitMQ · "Postgresql" → PostgreSQL · "Django Rest API" → Django REST Framework · "Django Framework" → Django · "Jwt" → JWT · "Solid Principles" → SOLID Principles | A badly formed skill won't match a correctly spelled search, and inconsistent casing reads as careless. |
| **Removed:** "Ngnix" (Nginx) | Misspelled. Its only evidence is your two-month ERP start, which this profile deliberately doesn't describe, so "where did you use Nginx?" would lead to a story that contradicts your resume dates. |
| **Removed:** JMeter Load Testing | It pulls performance-testing and QA recruiters, a market you aren't targeting. |
| **Not added:** Selenium | Your evidence is SeleniumBase, from an old skills list. On Naukri "Selenium" is mainly a test-automation keyword. Browser Automation and Playwright cover the real skill. |
| **Kept, at the bottom:** Docker Compose, Design Patterns, SOLID Principles, Swagger, Object Oriented Programming, LLM API Integration | Real, but rarely what a recruiter filters on. LLM API Integration is backed by HireBeacon's LLM-based skill matching. |

---

## 4. Employment

### Delete: Neocraft Technologies, Mobile / App Developer (Jul 2023 – Dec 2023)
**Delete the whole entry.**
- "App Developer" is a searchable designation, so mobile-app recruiters find you for roles you don't want.
- Neither resume lists it, so a recruiter comparing your resume with your profile sees a mismatch.

### Edit: EngiNeo Solutions Pvt Ltd.

| Field | Value |
|---|---|
| Current employment | Yes |
| Employment type | Full-time |
| Designation | `Software Engineer - Data` (unchanged; your confirmed official title) |
| Joining date | Nov 2024 (unchanged) |
| Notice period | 1 Month |
| Current salary | ₹7,50,000 |

**Job profile** (replace everything currently there):

```
Promoted from Associate Software Engineer - Data to Software Engineer - Data in April 2026.
Since April 2026:
1. Developed the end-to-end backend for a client travel-aggregator web portal and deployed it on AWS (ECR, EKS, CloudWatch, S3).
2. Built data-extraction (web scraping) services for hotel websites fronted by enterprise bot-management platforms (Kasada, Akamai), collecting publicly available data within each site's terms of service and at polite rate limits.
3. Upgraded the in-house data-extraction framework to multi-browser-engine support, so collectors pick a rendering engine per target.
4. Build ETL on Databricks with PySpark through bronze, silver and gold Delta Lake layers into Elasticsearch, and a streaming API that serves curated data to clients in chunks.
5. Wrote backend services in Golang alongside the Python stack.
Before April 2026:
6. Built a database automation pipeline for a Big-4 consulting firm's schema-less platform (Excel to JSON to PostgreSQL via APIs, with parent-child mapping and foreign-key resolution), cutting manual effort by about 70%.
7. Implemented Redis caching and rate limiting that removed 40%+ of redundant API calls, behind a layered API security stack (API keys, IP allow-listing, JWT, CORS).
8. Built a distributed microservices platform in FastAPI and Django for a US travel-domain client, for automated data aggregation and monitoring: Playwright for JavaScript-rendered pages, Requests with BeautifulSoup for HTTP extraction, and Celery, RabbitMQ and Redis for distributed processing over PostgreSQL and MongoDB.
Also at Engineo:
9. Built onboarding workflows, authentication and configuration for a multi-tenant architecture.
```
**1,688 characters.**
**If Naukri's limit is lower, merge items 3 and 5 first. Never cut items 6 and 7**: they hold your only two employer-side numbers.

**Why it reads this way:**
- **Grouped by the promotion date.** It's the one date nobody disputes. A reader can tell what's recent, and the
  open Nov/Dec 2024 question never comes up.
- **Tense follows the record.** Finished work is past tense ("Built", "Upgraded", "Wrote"); the ongoing Databricks
  pipeline is present tense, as your master profile records it.
- **The Kasada/Akamai line uses exactly the wording your master profile records**, plus "(web scraping)" for search.
  The technique clause that appears in your resume and the LinkedIn copy ("session and fingerprint handling…") is
  left out here, because the master profile doesn't record it. See [`05`](05-red-team-review.md), open item 2.
- **"Architected" and "Engineered" become "Built".** At two years, "architected" invites a system-design grilling
  you'd have to win.
- **"Capable of processing high data volumes" is gone.** It was an unquantified claim; the platform still appears,
  with its real stack and client.
- **The multi-tenant work is outside both groups.** Its period isn't recorded, so it isn't placed in one.
- **No ERP line.** Saying you started in Nov 2024 as an "Associate Technical Consultant" would contradict your
  resume, which dates Associate Software Engineer – Data from Nov 2024.

**Key skills for this entry** (Naukri shows them under the job):
```
Python, FastAPI, Django, Web Scraping, Playwright, AWS, PostgreSQL, Celery, RabbitMQ, Redis, MongoDB, Elasticsearch, PySpark, Golang, Docker
```

---

## 5. IT skills

IT Search lets a recruiter pick up to 5 skills with a **minimum experience for each**. Your table currently says
**1 Year 0 Month** and **2025** for everything. The values below are the **honest maximums from your recorded work**:
- Engineering work counts from **Dec 2024**, the conservative start.
- Skills evidenced **only in the associate role** stop at **Mar 2026**.
- Skills evidenced **only in the current role** start at **Apr 2026**.

| Skill | Version | Last used | Experience | Basis |
|---|---|---|---|---|
| Python | 3.x | 2026 | 1 Year 10 Months | Both roles |
| FastAPI | – | 2026 | 1 Year 10 Months | Both roles |
| Web Scraping | – | 2026 | 1 Year 10 Months | Extraction work in both roles |
| Data Extraction | – | 2026 | 1 Year 10 Months | Both roles |
| REST API | – | 2026 | 1 Year 10 Months | API work in both roles |
| Docker | – | 2026 | 1 Year 10 Months | Associate role; ECR/EKS container deployment in the current role |
| Django | – | 2026 | 1 Year 4 Months | Associate role, Dec 2024 – Mar 2026 |
| Django REST Framework | – | 2026 | 1 Year 4 Months | Associate role |
| PostgreSQL | – | 2026 | 1 Year 4 Months | Associate role. HireBeacon and XBRL are personal projects, not counted. |
| MongoDB | – | 2026 | 1 Year 4 Months | Associate role |
| Redis | – | 2026 | 1 Year 4 Months | Associate role |
| Celery | – | 2026 | 1 Year 4 Months | Associate role |
| RabbitMQ | – | 2026 | 1 Year 4 Months | Associate role |
| Playwright | – | 2026 | 1 Year 4 Months *(confirm)* | Associate role. Raise it only if you've used Playwright at work since April 2026. |
| BeautifulSoup | – | 2026 | 1 Year 4 Months | Associate role |
| OpenSearch | – | 2026 | 1 Year 4 Months | AWS OpenSearch, associate role |
| Elasticsearch | – | 2026 | 0 Years 6 Months | Current role |
| AWS | – | 2026 | 0 Years 6 Months *(confirm)* | ECR/EKS/CloudWatch/S3 in the current role. Raise it to include your associate-role S3 and OpenSearch work, counted from when that work started. |
| Golang | – | 2026 | 0 Years 6 Months | Current role only |
| PySpark | – | 2026 | 0 Years 6 Months *(confirm)* | Current role. Raise it only if your associate-role Databricks work used PySpark. |
| Databricks | – | 2026 | 0 Years 6 Months *(confirm)* | As above. The associate role had "early exposure". |

**Rules:**
- **Python version "3.x"**, not "Python 13". "13" reads as a typo for 3.13.
- **Never round up.** A recruiter searching "Golang ≥ 1 year" shouldn't find you yet. If they did, you'd fail the
  first technical question.
- **Update monthly, and only what you used.** On the 1st of each month, add one month to the skills you actually
  used that month. Skills you stopped using in March 2026 don't grow.
- **The six currently-used skills at 1 year 10 months** (Python, FastAPI, Web Scraping, Data Extraction, REST API,
  Docker) **reach 2 years in Dec 2026**. That's when you first qualify for "≥ 2 years" IT searches. Set a reminder.

---

## 6. Projects

### Delete both Android projects
"ChatBot" (Kotlin, Firebase) and "Android App (Stock Market Learning App)" both point at mobile development.
**Delete both.**

### Add: HireBeacon

| Field | Value |
|---|---|
| Project title | `HireBeacon - Live Job-Intelligence Platform` |
| Tag / associated with | Not tagged to an employer (personal project) |
| Client | Self |
| Status | In progress |
| Worked from | **[your real start month] 2026** |
| Project site | Offsite |
| Nature of employment | Part time |
| Team size | 1 |
| Role | Solo developer |
| Skills used | Python, Web Scraping, PostgreSQL, pgvector, GitHub Actions, Next.js, TypeScript, LLM API Integration |

**Details:**
```
Personal project. A live web platform at hirebeacon.in that surfaces private-sector job openings crawled from the applicant-tracking-system career pages of 4,959 companies, plus exam and recruitment notices from central and state government recruiting bodies; about 70,000 live listings. I reverse-engineered keyless, undocumented ATS endpoints through browser network inspection with anti-bot handling, normalising every vendor's payload into one common format, and scheduled daily crawls keep listings refreshed. Ingestion is idempotent and self-healing: a close-out gate skips deletion when a source returns under 50% of its baseline, so a partial crawl never wipes live listings. Resume-to-job matching uses LLM skill extraction, MiniLM embeddings and pgvector. 336 automated tests.
```
**786 characters**

**Role description:**
```
Designed and built the whole platform alone, and run it: crawlers, ingestion pipeline, PostgreSQL database, semantic matching and the web app.
```
**142 characters**

> **Playwright is deliberately not listed for HireBeacon.** Your master profile records HireBeacon's crawling as
> HTTP work against undocumented ATS APIs, with no browser automation. Your resume's HireBeacon line does list
> Playwright. If HireBeacon uses Playwright, tell me and I'll record it. Until then, "How does HireBeacon use
> Playwright?" is a question you shouldn't invite.

### Add: XBRL Intelligence Engine

| Field | Value |
|---|---|
| Project title | `XBRL Intelligence Engine - Multi-Source Financial Data ETL` |
| Client | Self |
| Status | **[In progress / Finished]**, whichever is true |
| Worked from | **[your real start month] 2026** |
| Project site | Offsite |
| Nature of employment | Part time |
| Team size | 1 |
| Role | Solo developer |
| Skills used | Python, FastAPI, Asynchronous Programming, SQLAlchemy, PostgreSQL, Alembic, Pydantic, Docker, ETL |

**Details:**
```
Personal project. An async FastAPI service that ingests XBRL and iXBRL financial filings from SEC EDGAR, EU ESEF and direct upload into one canonical financial model, covering 24,852 facts across 71 filings. Cross-source reconciliation flags value and precision discrepancies between sources, and bitemporal restatement detection catches revised figures. Backed by 135 unit and isolated-PostgreSQL integration tests and shipped as a hardened non-root multi-stage Docker image. Code: github.com/aman0981/XBRL_Engine
```
**514 characters**

**Role description:**
```
Designed and built the service alone: ingestion, canonical data model, reconciliation logic, tests and container.
```
**113 characters**

> **Why "Personal project" and "Part time":** both were built alongside a full-time job. Saying so up front stops a
> recruiter wondering about moonlighting. If asked: "Personal projects I build in my own time, to go deeper on
> crawling and data engineering."

---

## 7. Profile summary

```
Python backend and web-scraping engineer with 2 years at Engineo Solutions; promoted to Software Engineer - Data in April 2026. Built a database automation pipeline that cut manual effort by about 70%, and Redis caching and rate limiting that removed 40%+ of redundant API calls. Developed the end-to-end backend for a client travel-aggregator portal and deployed it on AWS (ECR, EKS, CloudWatch, S3). Built data-extraction services for hotel websites fronted by Kasada and Akamai, collecting publicly available data within each site's terms of service and at polite rate limits, and upgraded our in-house extraction framework to multi-browser-engine support. Stack: FastAPI, Django, Celery, RabbitMQ, Redis, PostgreSQL, MongoDB, Playwright. I have also written backend services in Golang, and build ETL on Databricks with PySpark. Outside work I built hirebeacon.in, a live platform whose crawlers cover 4,959 company career pages (336 automated tests). 200+ LeetCode/HackerRank problems solved.
```
**996 characters**

- **Numbers come first.** Naukri truncates the summary behind "Read More", so the 70% and 40%+ results, the promotion and AWS all sit before the cut.
- **Removed:** "A passionate Software Engineer"; "VS Code" and "Postman" (tools, not skills); vague category words such as "Application Development" and "automation tool such as…".
- **Golang is its own sentence**, not "Python and Golang" for two years. The IT-skills table on the same page shows six months, and the two must agree.

---

## 8. Accomplishments

### Online profile (add)
| Profile | URL |
|---|---|
| LinkedIn (keep; switch to the vanity URL once you claim it) | `https://www.linkedin.com/in/aman-nikumb-6922a6216/` |
| GitHub | `https://github.com/aman0981` |
| LeetCode | `https://leetcode.com/u/aman_147/` |
| HackerRank | `https://www.hackerrank.com/profile/amannikumbh73` |

### Work sample (add, in this order)
| Title | URL | Description |
|---|---|---|
| HireBeacon - live platform | `https://hirebeacon.in` | `Personal project: live job-intelligence platform crawling 4,959 company career pages.` |
| HireBeacon - source code | `https://github.com/aman0981/HireBeacon` | `Crawlers, idempotent ingestion and pgvector matching; 336 automated tests.` |
| XBRL Intelligence Engine | `https://github.com/aman0981/XBRL_Engine` | `Async FastAPI financial-data ETL; 24,852 facts, 135 tests.` |

The live listing count isn't quoted anywhere it can go stale. hirebeacon.in showed 69,318 on 3 Oct and 70,467 on
12 Oct, and a recruiter who clicks through should see a number that agrees with yours. The prose says "about 70,000".

### Certifications: make them match your resume exactly
Your resume lists **Django Developer (LinkedIn Learning), Build REST APIs with FastAPI, and 100 Days of Code
(Udemy)**. Naukri should list the same three, and nothing else.

| Action | Certification |
|---|---|
| **Delete** | Java Programming Masterclass for Software Developers (Udemy). It pulls Java recruiters into a Python profile. |
| **Add** | Become a Django Developer (LinkedIn Learning) |
| **Add** | Build REST APIs with FastAPI |
| **Add** | 100 Days of Code: The Complete Python Pro Bootcamp (Udemy) |

**Before adding, open each certificate and copy its exact title, issuer and URL.** If you can't produce one of the
three, remove it from your resume too, so the two documents always match.

---

## 9. Education

| Field | Value |
|---|---|
| B.Tech / B.E. Computer Science and Engineering, GITA Autonomous College, Bhubaneswar, 2020–2024, Full Time | **Add grading: Scale of 10 → 8.54** |
| Class XII, CBSE, 2020 | Keep as is |

GPA 8.54 is verified. Recruiters who filter on grades may treat a blank as "below the cutoff".

---

## 10. Career profile

| Field | Current | Set to |
|---|---|---|
| Current industry | IT Services & Consulting | Keep |
| Department | Engineering - Software & QA | Keep |
| Role category | Software Development | Keep |
| Job role | Back End Developer | Keep |
| Desired job type | Permanent | Keep |
| Desired employment type | Full Time | Keep |
| Preferred job roles | Software Engineer, **Associate Software Engineer**, Python and Django Developer | **Back End Developer, Software Engineer / Software Development Engineer, Python Developer**, plus a data-extraction or web-scraping role if Naukri's list offers one. **Remove "Associate Software Engineer"**: it signals you'd accept a step down and pulls in junior budgets. |
| Preferred work location | Ghaziabad, Delhi / NCR, Pune, Gurgaon/Gurugram, Ahmedabad, Noida, Jaipur, Indore | **Gurgaon/Gurugram, Delhi / NCR, Noida, Ghaziabad.** Remove Pune, Ahmedabad, Jaipur and Indore. If the list offers "Remote", "Work from home" or "Anywhere in India", add it. If it doesn't, find remote roles through the "Work from home" filter when you search. |
| Expected salary | (not visible in your screenshots) | **₹14,00,000** (see below) |

### The expected-salary rule

| Situation | Say |
|---|---|
| **Naukri profile field and most application forms** | **₹14 LPA.** An 87% hike, well above your 50% floor, and inside most 2–4 year budgets. Profile and form fields can act as filters, and a figure above the budget can screen you out before anyone reads further. |
| **Roles whose posted or estimated band starts at ₹18L or more** (in your shortlist: Safe Security, Expedia, Atlys, Ottimate, NextDimension AI, GobbleCube, Level AI, Anaplan, MongoDB, GitLab, Supabase) | **₹16–18 LPA**, the anchor from your shortlist's negotiation section. |
| **Roles with a posted band that tops out lower** (e.g. TravClan, ₹7–14L) | **The top of their band.** Never quote above a posted maximum. |

**Use one figure per company.** Whatever you write on a company's form becomes the starting point of that
negotiation. **₹14L is adjustable.** If you change it, change it here and in
[`04-activity-plan.md`](04-activity-plan.md).

---

## 11. Resume upload

**Replace the uploaded file with the rebuilt [`../resume/submit/Aman_Nikumb_Resume.pdf`](../resume/submit/Aman_Nikumb_Resume.pdf)**
(2026-10-12).
- **What changed:** the file uploaded on 10 Oct reads, to resume-parsing software, as "AMAN NI KUMB / Ba c k e n d E
  ng i n e e r". The tagline letter-spacing broke the words. The rebuilt file reads "AMAN NIKUMB / Backend Engineer |
  Data Extraction & Automation".
- **Re-uploading should also update the "Profile last updated" date.**
- **Do this only after [`04`](04-activity-plan.md) Day-0 step 1** (the date question), because the resume states
  Associate Software Engineer – Data from Nov 2024.

---

## 12. Delete checklist

Tick each one off:
- [ ] Employment: Neocraft Technologies, Mobile / App Developer
- [ ] Projects: ChatBot (Android)
- [ ] Projects: Android App (Stock Market Learning App)
- [ ] Certification: Java Programming Masterclass for Software Developers
- [ ] IT skills: version "Python 13" (replace with 3.x); every "2025" and "1 Year 0 Month" (use §5)
- [ ] Key skills: "Ngnix" and "JMeter Load Testing"
- [ ] Summary: "passionate", "VS Code", "Postman"
- [ ] Employment text: "Architected", "Engineered", "capable of processing high data volumes"
- [ ] Preferred roles: "Associate Software Engineer"
- [ ] Preferred locations: Pune, Ahmedabad, Jaipur, Indore

---

**Next:** [`03-keyword-and-search-strategy.md`](03-keyword-and-search-strategy.md) shows how these changes play out in recruiter searches.
