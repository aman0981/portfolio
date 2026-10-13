# Keyword Strategy & Recruiter Search Simulation

---

## The placement rule on Naukri

Two kinds of search reach you. One is documented by Naukri; the other isn't, fully.

| Search type | What it reads | Consequence |
|---|---|---|
| **IT Search** (up to 5 skills, each with a minimum experience). **Confirmed** by Naukri. | Your **IT skills table**, with its years and months. It reads the full resume only if the recruiter ticks "Search IT Skills in the Entire Resume also". | The table's durations are **filters**. Honest, current values matter more than anything written elsewhere. |
| **Keyword search** (Any / All / Exclude, Boolean). The operators are confirmed; **the exact fields it reads are not documented.** | Almost certainly your profile text: headline, key skills, employment, summary, projects. Whether it also reads your uploaded resume is unconfirmed. | Put every term you want to be found for in profile text. That's correct whichever way the resume question falls. |

A keyword in **two or more fields** is safer than one in a single field. The headline and first key skills
typically appear on the results card. The employment text and summary are read once a recruiter opens the profile.

---

## Keyword map: where each term lives after the rewrite

Generated from [`02-profile-copy.md`](02-profile-copy.md), not filled in by hand.

| Keyword | Headline | Key skills | Employment | Summary | IT skills | Projects |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Python | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Golang | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| FastAPI | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Django | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| REST API(s) | ✓ | ✓ |  |  | ✓ |  |
| Microservices | ✓ | ✓ | ✓ |  |  |  |
| Web Scraping | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Data Extraction | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| Playwright | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| AWS | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| PostgreSQL | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Celery · RabbitMQ · Redis | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| Elasticsearch |  | ✓ | ✓ |  | ✓ |  |
| PySpark · Databricks |  | ✓ | ✓ | ✓ | ✓ |  |
| Kasada · Akamai |  |  | ✓ | ✓ |  |  |
| MongoDB |  | ✓ | ✓ | ✓ | ✓ |  |
| Backend | ✓ | ✓ | ✓ | ✓ |  |  |

- **Kasada and Akamai are deliberately not key skills.** They're bot-management platforms, not your tools. Listing
  them as skills would read as a claim to operate them. In the employment text and summary they say exactly what's
  true: you built extraction for hotel websites fronted by them.
- **Web Scraping is now an IT skill.** IT Search is the one filter Naukri documents, so a "Web Scraping ≥ 1 year"
  search should find your differentiator.

---

## Recruiter search simulation

Thirteen searches that recruiters for your target roles plausibly run. "Before" is your profile in the 2026-10-12
screenshots; "After" is the profile with [`02`](02-profile-copy.md) applied.

| # | Search | Before | After | Why |
|---|---|:-:|:-:|---|
| 1 | Keyword `"web scraping" AND python`, 1–4 yrs, Delhi NCR | ✗ | ✓ | "Web Scraping" was in no field; now it's in six. |
| 2 | Keyword `python AND (django OR fastapi)`, 2–5 yrs, Gurugram | ✓ | ✓ | Already strong. |
| 3 | Same as #2, plus **current salary ₹7–12L** | ✗ | ✓ | ₹6.3L fell below the band; ₹7.5L sits inside it. |
| 4 | Keyword `golang`, 1–4 yrs, NCR | ✗ | ✓ | Golang was absent from every field. Being found doesn't make you a fit for Go-first roles; see the alert note below. |
| 5 | Keyword `playwright OR selenium`, plus python | ✗ | ✓ | Neither was in profile text; Playwright now is. |
| 6 | Keyword `aws AND python AND backend`, 2–5 yrs | ✗ | ✓ | AWS was absent. |
| 7 | Keyword `microservices AND python` | ~ | ✓ | Only the singular "microservice" appeared, and whether search matches the plural isn't documented. The exact plural is now in three fields. |
| 8 | Keyword `"data extraction" OR "web crawling"` | ✓ | ✓ | An OR query, and "Web Crawling" was in your summary. Now it's covered in several fields. |
| 9 | Keyword `elasticsearch OR pyspark`, python, 1–4 yrs | ✗ | ✓ | Both were absent. |
| 10 | **IT Search:** Python ≥ 1 yr AND FastAPI ≥ 1 yr | ✓ | ✓ | 1y0m passed ≥ 1, and 1y10m still does. |
| 11 | **IT Search:** Python ≥ 2 yrs AND Django ≥ 1 yr | ✗ | ✗ *(Python ✓ from Dec 2026)* | Python is honestly 1y10m now. Django (1y4m) already passes ≥ 1. **Don't inflate.** |
| 12 | **IT Search:** Golang ≥ 1 yr | ✗ | ✗ | You have about 6 months of Go. Keyword search (#4) finds you; this filter honestly shouldn't. |
| 13 | Preferred location = Pune / Ahmedabad / Jaipur / Indore | ✓ *(unwanted)* | ✗ *(intended)* | You were appearing for cities outside your search, which generates calls you'd decline. |

### Scoreboard

| | Before | After |
|---|---|---|
| Searches you should appear in (1–11) | **3 of 11** (2, 8, 10), plus partial on 7 | **10 of 11** (all except 11, which opens for Python in Dec 2026) |
| Searches you shouldn't appear in (12, 13) | Correctly out of 12; **wrongly in** 13 | Correctly out of both |

**Being included is not the same as ranking first.** A search like #2 matches thousands of profiles. The rewrite gets
you into the pool; your place within it depends on recency (log in), relevance (standard skill names) and the
strength of your results card. **Search 3 is the most valuable fix on this page.** It's a filter you were failing
outright, and one field fixes it.

---

## Job alerts to save

Set these up on Naukri's job search, as a job seeker, so you see new roles early:

| Alert | Keywords | Filters |
|---|---|---|
| Scraping | `web scraping python` · `data extraction engineer` · `crawler python` | Experience 1–4 · Delhi/NCR + work from home · posted in last 3 days |
| Python backend | `python backend fastapi` · `django developer` | Experience 2–5 · Delhi/NCR + work from home · salary ≥ ₹10L |
| Go-plus-Python backend | `golang python backend` | Experience 1–4 · Delhi/NCR + work from home |

**On the Go alert:** apply where Go is one of several languages or is listed as a plus. Skip roles that need years
of production Go; at about six months, those screens are lost on the first technical question.

Check the alerts daily during the active search and apply within the first day or two. Applicant piles grow fast:
your own shortlist saw LinkedIn postings pass 200 applicants within days. A recruiter reviewing in order may
shortlist before reaching late applicants.

---

**Next:** [`04-activity-plan.md`](04-activity-plan.md) has the day-0 checklist, the daily routine and the screening-answer bank.
