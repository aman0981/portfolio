# Outreach Templates

Every message you send a recruiter, HR inbox or referrer, in one place. All facts come from
[`../master-profile.md`](../master-profile.md). Don't add numbers or skills that aren't recorded there.

**Attach:** [`../submit/Aman_Nikumb_Resume.pdf`](../submit/Aman_Nikumb_Resume.pdf), Resume A (Backend Engineer +
Web Scraping), for almost everything. Send Resume B (`Aman_Nikumb_Resume_Python_Engineer.pdf`) only when the role is
about ETL, Spark or data pipelines. Both were rebuilt on 2026-10-12, so resume-parsing software now reads the title
"Backend Engineer" as words; the old files read "Ba c k e n d E ng i n e e r".

**Links in plain text:** use `linkedin.com/in/aman-nikumb-6922a6216` until you claim the shorter vanity URL. A
plain-text email shows the link literally, so it has to work as typed.

**The live listing count is "about 70,000".** hirebeacon.in showed 69,318 on 3 Oct and 70,467 on 12 Oct. Re-check
`hirebeacon.in/about` before each batch of sends.

> **Revised 2026-10-14:** section 1 is now an application email for a posted opening, not an enquiry about
> openings. You only email where you've seen a role.
>
> **Revised 2026-10-12 after the red-team review.** If you've already used the earlier LinkedIn connection note or
> "top choice" message, these versions replace them. The earlier ones tied Go to your scraping work ("I build
> production scrapers in Python and Go"), which your record doesn't support.

---

## 1. Application email for a posted opening

Use this only for a role you've seen posted. It applies for that role; it doesn't ask whether there are openings.

A recruiter decides in a few seconds, from three things:
1. the **subject line**
2. the **preview line**, the first ~100 characters an inbox shows after the subject
3. whether the **bullets match the posting's must-haves**

The template is built around exactly those three.

**Before you write (2 minutes):**
1. **Apply through the posting's official channel first** (Naukri, LinkedIn or the careers page). Many companies
   shortlist only from their applicant-tracking system; the email makes a recruiter go and find you there.
2. **Copy the posting's three most important must-haves**, word for word.
3. **For each one, take the matching bullet from the evidence bank below**, and start it with the posting's own words.

You decided this email states **neither CTC nor notice period**. The one exception is under *Sending rules*.

### Subject line

```
Application: [Exact Job Title] ([Job ID]) – Aman Nikumb, 2 yrs Python
```
For scraping roles:
```
Application: [Exact Job Title] ([Job ID]) – Aman Nikumb, Web Scraping
```

- **Copy the exact job title.** Recruiters run several roles at once, and the title plus ID tells them which requisition this is in one glance. It also makes the email findable when they search their inbox.
- **Drop the brackets if there's no job ID.**
- **End with your one-phrase fit**, so the subject alone says what you are.

### Email for Python backend roles

Pre-filled for a typical Python backend posting. Swap any bullet for one from the evidence bank that matches *this* posting better.

```
Hi [First name],

I've applied for the [Job Title] role at [Company] ([job link or ID]). I'm a Python backend engineer with 2 years at Engineo Solutions, Gurugram, promoted to Software Engineer – Data within 17 months. How my work matches the role:

• [Python, FastAPI / Django]: Built a distributed microservices platform in FastAPI and Django for a US travel client, with Celery, RabbitMQ and Redis over PostgreSQL and MongoDB.
• [AWS / cloud]: Developed the end-to-end backend for a client travel-aggregator portal and deployed it on AWS (ECR, EKS, CloudWatch, S3).
• [Performance at scale]: Implemented Redis caching and rate limiting that removed 40%+ of redundant API calls, and a database automation pipeline that cut manual effort by about 70%.

Live proof: hirebeacon.in, a platform I built alone that crawls 4,959 company career pages (336 automated tests).

My resume is attached, and I'd welcome a short call.

Best regards,
Aman Nikumb
Software Engineer – Data, Engineo Solutions
+91 85140 87234 | amannikumbh73@gmail.com
linkedin.com/in/aman-nikumb-6922a6216 | github.com/aman0981
```

### Email for web scraping / data extraction roles

```
Hi [First name],

I've applied for the [Job Title] role at [Company] ([job link or ID]). I'm a Python engineer with 2 years building production web scraping and data-extraction systems at Engineo Solutions, Gurugram, promoted to Software Engineer – Data within 17 months. How that matches the role:

• [Web scraping in production]: Built data-extraction services for hotel websites fronted by Kasada and Akamai, collecting public data within each site's terms of service and at polite rate limits.
• [Browser automation / Playwright]: Built a distributed extraction platform for a US travel client (Playwright, Requests, BeautifulSoup, Celery, RabbitMQ) and upgraded our in-house framework to multi-browser-engine support.
• [Reliable crawling at scale]: Run hirebeacon.in, my live crawler across 4,959 company career pages, with idempotent ingestion and a close-out gate that stops a partial crawl deleting live listings (336 tests).

My resume is attached, and I'd welcome a short call.

Best regards,
Aman Nikumb
Software Engineer – Data, Engineo Solutions
+91 85140 87234 | amannikumbh73@gmail.com
linkedin.com/in/aman-nikumb-6922a6216 | github.com/aman0981
```

**Why it's built this way:**

| Element | What it does for the recruiter |
|---|---|
| **The first sentence names the role, the company and that you've applied** | It's the inbox preview. The recruiter knows which requisition this is before opening it. |
| **The second sentence: Python, 2 years, Gurugram, promoted within 17 months** | Answers the three screening questions they ask first: stack, experience, location. The promotion counters "3+ years" without raising it. |
| **Each bullet starts with the posting's own words** | Recruiters screen by matching requirements to evidence. This does the matching for them, in their vocabulary. |
| **Every bullet has an outcome or a named system** | "Built X for a US travel client" and "40%+ fewer calls" read as proof; a list of skills reads as a claim. |
| **One live link** | hirebeacon.in can be checked in a minute. Almost nobody at two years has one. |
| **Under 150 words** | It fits on one phone screen, with no scrolling before the decision. |

**If you emailed instead of applying on a portal**, change "I've applied for" to "I'm applying for".

### Evidence bank: swap bullets to match the posting

Start each bullet with the posting's own words in place of the [bracket], then paste the matching proof. **Use three
bullets, all must-haves.** If a must-have isn't in this table, don't invent a bullet for it; use your next-strongest
match instead.

| If the posting's must-haves include… | Use this proof |
|---|---|
| Python, FastAPI, Django, REST APIs, microservices | Built a distributed microservices platform in FastAPI and Django for a US travel client, for automated data aggregation and monitoring. |
| AWS, cloud deployment, Docker, EKS | Developed the end-to-end backend for a client travel-aggregator portal and deployed it on AWS (ECR, EKS, CloudWatch, S3). *(EKS is deployment-level: don't claim cluster administration.)* |
| Celery, RabbitMQ, background jobs, message queues | Built Celery and RabbitMQ pipelines for distributed background processing on a microservices platform for a US travel client. |
| Async Python, asyncio | Built an async FastAPI service (async SQLAlchemy, asyncpg) that ingests SEC EDGAR and EU ESEF filings into one model: 24,852 facts, 135 automated tests. |
| PostgreSQL, SQL, data modelling | Built an Excel-to-JSON-to-PostgreSQL pipeline with parent-child mapping and foreign-key resolution for a Big-4 consulting firm's platform, cutting manual effort by about 70%. |
| Redis, caching, performance, rate limiting | Implemented Redis caching and rate limiting that removed 40%+ of redundant API calls. |
| API security, authentication, JWT | Built a layered API security stack: API keys, IP allow-listing, JWT and CORS. |
| Multi-tenant, SaaS, onboarding | Built onboarding workflows, authentication and configuration for a multi-tenant architecture. |
| Webhooks, event-driven, real-time | Integrated an event-driven webhook system delivering real-time alerts and job updates to clients. |
| Web scraping, crawling, anti-bot | Built data-extraction services for hotel websites fronted by Kasada and Akamai, collecting public data within each site's terms of service and at polite rate limits. |
| Browser automation, Playwright, JavaScript-rendered sites | Used Playwright for JavaScript-rendered pages and Requests with BeautifulSoup for HTTP extraction, on a distributed platform for a US travel client. *(If the posting says Selenium, write Playwright; don't claim Selenium.)* |
| Scraper reliability, monitoring, scale | Run hirebeacon.in, a live crawler across 4,959 company career pages, with idempotent ingestion and a close-out gate that stops a partial crawl from deleting live listings. |
| Reverse engineering, APIs, network analysis | Reverse-engineered keyless, undocumented applicant-tracking-system APIs through browser network inspection for hirebeacon.in. |
| ETL, data pipelines, PySpark, Databricks | Build ETL on Databricks with PySpark through bronze, silver and gold Delta Lake layers into Elasticsearch. |
| Elasticsearch, search APIs | Built a streaming API that serves curated data to clients in chunks, with Elasticsearch queries built from each client's filters. |
| Golang *(only when it's one of several languages or "a plus")* | Wrote backend services in Golang alongside the Python stack. |
| Testing, Pytest, code quality | 471 automated tests across two solo projects (336 on HireBeacon, 135 on XBRL Engine). |
| LLM / AI integration | Built resume-to-job matching for hirebeacon.in using LLM skill extraction, MiniLM embeddings and pgvector. |
| Problem solving, DS&A | 200+ LeetCode and HackerRank problems solved. |

**Never claim these. They aren't in your record:** Scrapy, Kafka, Kubernetes administration, OAuth, Airflow,
Flask, Selenium.

### Follow-up (5–6 working days later, reply in the same thread, once only)

```
Hi [First name], following up on my application for [Job Title] ([Job ID]) sent on [date]. I'm very interested in the role and happy to share anything that helps your review. Thanks, Aman
```

### First-glance checklist: before you hit send

- [ ] The subject has the **exact** job title, and the job ID if one is posted.
- [ ] The first line names the role and the company, both spelled correctly.
- [ ] Three bullets, each starting with the posting's own words for a must-have.
- [ ] Every bullet comes from the evidence bank, so there are no new claims.
- [ ] Under 150 words above the signature.
- [ ] `Aman_Nikumb_Resume.pdf` attached (Resume B for ETL or data-pipeline roles).
- [ ] You've applied on the official channel too, or you've changed "I've applied for" to "I'm applying for".
- [ ] Sent within 48 hours of the posting going up.

### Sending rules

| Rule | Why |
|---|---|
| **Who to email:** the recruiter or hiring manager named on the posting; otherwise the address in the posting; otherwise the careers email on the company's own site. | A named person who owns the requisition reads it; a shared inbox may not. |
| **Send within 48 hours of the posting, on a weekday morning (9:30–11:00 IST).** | Popular postings pass 200 applicants within days, and early emails get read before the pile. |
| **One email per role, personal "To", no BCC.** | Mass mail reads as mass mail. |
| **CTC and notice period: leave them out**, unless the posting explicitly asks applicants to state them in the email. Then add one line from the [answer bank](../../naukri/04-activity-plan.md): "Current CTC ₹7.5 LPA, notice period 1 month." | Your decision stands, but ignoring an instruction written in the posting gets an application set aside. |
| **Only addresses the company has published.** Never buy lists or scrape personal emails. | It keeps you clear of India's data-protection rules, and bought lists land in spam. |
| **At most one follow-up.** | A second chase rarely helps. |

### Tracker (copy into a sheet)

| Date sent | Company | Job title | Job ID | Applied via | Contact | Email (backend / scraping) | Follow-up due | Status |
|---|---|---|---|---|---|---|---|---|

---

## 2. LinkedIn referral request (template; first used for YipitData)

**Connection note** (under LinkedIn's 200-character limit for free accounts):

```
Hi [Name], I've built Python data-extraction services for hotel websites fronted by Kasada and Akamai, within terms of service. Keen to hear about [web scraping / backend] roles at [Company]. Connect?
```

**Message after they accept:**

```
Hi [Name],

Thanks for connecting. I noticed [Company]'s [Role] role [is open / closed recently], and I'd love to be considered [for it / if it reopens, or for a similar role on the team].

A quick summary of my background:
• Engineo Solutions, Gurugram, about 2 years; promoted to Software Engineer – Data in April 2026
• Built data-extraction services for hotel websites fronted by Kasada and Akamai, collecting public data within each site's terms of service
• Upgraded our in-house extraction framework to support multiple browser engines
• Built hirebeacon.in, a live crawler across 4,959 company career pages that keeps about 70,000 listings refreshed

If you think I'd be a good fit, would you be comfortable referring me, or pointing me to the right recruiter? I'm happy to send my resume, and my notice period is 30 days.

Thank you for your time.

Best regards,
Aman Nikumb
+91 85140 87234 | amannikumbh73@gmail.com
```

**Follow-up after 5–7 days, once:**

```
Hi [Name], just following up on my note below. No worries if now isn't a good time, and thanks either way!
```

**What works:**
- Message engineers on the target team first, then a recruiter.
- Contact 3–4 people per company, not 15.
- Personalise one line per person.

---

## 3. LinkedIn "Mark as top choice" message

**Scraping / crawler roles:**
```
Hi, [Company] is my top choice because [reason]. I build data-extraction services in Python, including for hotel websites fronted by Kasada and Akamai, and run hirebeacon.in, a live crawler across 4,959 company career pages. I can join within 30 days.
```

**Python backend roles:**
```
Hi, [Company] is my top choice because [reason]. I'm a Python backend engineer (FastAPI, Django, Celery, AWS) with 2 years' experience, promoted in April 2026, and I have also written backend services in Go. I can join within 30 days.
```

| Company | [reason] |
|---|---|
| Safe Security | the role uses Python and Go for backend services, and I've written both at work |
| Atlys | the role pairs backend work with browser automation and travel, which is exactly what I do now |
| Ottimate | I want to build Django and Postgres services that automate real finance workflows |
| Expedia | I've spent two years building travel data and backend systems, and want to do it at Expedia's scale |
| GobbleCube | building extraction for bot-protected sites is the work I enjoy most |
| NextDimension AI | I want to own backend systems and third-party integrations end to end |

If the box cuts you off, drop the part in brackets or the last sentence.
