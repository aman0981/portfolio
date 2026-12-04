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

> **Revised 2026-10-14:** section 1 is now the email you send when a company posts an opening (on LinkedIn or
> elsewhere) with an email address. It's rebuilt from your own email, keeping its structure.
>
> **Revised 2026-10-12 after the red-team review.** If you've already used the earlier LinkedIn connection note or
> "top choice" message, these versions replace them. The earlier ones tied Go to your scraping work ("I build
> production scrapers in Python and Go"), which your record doesn't support.

---

## 1. Application email for a job posted on LinkedIn (or anywhere with an email address)

**The situation:** a company posts an opening on LinkedIn and gives an email address. This email *is* your
application. It shows interest in that specific role, shows your experience and skills, and carries your resume
for HR's reference.

It keeps the structure of the email you were already sending: greeting, interest in the role, numbered
achievements, resume attached. Every line is now updated and specific.

You decided this email states **neither CTC nor notice period**. The one exception is under *Sending rules*.

### Subject line

```
Application for [Role] – Aman Nikumb | Python Backend | 2 Yrs Exp
```
For scraping roles:
```
Application for [Role] – Aman Nikumb | Python, Web Scraping | 2 Yrs Exp
```

**Use the role title exactly as the post wrote it.** HR teams often run several openings from one mailbox and sort
by subject.

### Email for Python backend / Python developer roles

```
Dear [Name / Hiring Team],

I came across your LinkedIn post about the [Role] opening at [Company] and would like to apply. I am a Python backend engineer with 2 years of experience at EngiNeo Solutions, Gurugram, where I was promoted to Software Engineer – Data in April 2026. I work with Python, FastAPI, Django, Celery, RabbitMQ, Redis, PostgreSQL, MongoDB, Docker and AWS.

Some of the work I have delivered:
1. Built a distributed microservices platform in FastAPI and Django for a US travel client, for automated data aggregation and monitoring, with asynchronous task pipelines on Celery and RabbitMQ.
2. Built an API gateway service and a cache service; Redis caching and rate limiting removed 40%+ of redundant API calls.
3. Built an RBAC service, and onboarding, authentication and configuration for a multi-tenant architecture.
4. Developed the end-to-end backend for a client travel-aggregator portal and deployed it on AWS (ECR, EKS, CloudWatch, S3).
5. Built a database automation pipeline (Excel to JSON to PostgreSQL) that cut manual effort by about 70%.

Outside work, I built hirebeacon.in, a live platform that crawls 4,959 company career pages, backed by 336 automated tests.

Please find my resume attached for your reference. I would welcome the opportunity to discuss how I can contribute to [Company].

Regards,
Aman Nikumb
+91 85140 87234 | amannikumbh73@gmail.com
linkedin.com/in/aman-nikumb-6922a6216 | github.com/aman0981
```

### Email for web scraping / data extraction roles

Same email, with a different opening line and achievements list:

```
Dear [Name / Hiring Team],

I came across your LinkedIn post about the [Role] opening at [Company] and would like to apply. I am a Python engineer with 2 years of experience building backend and web scraping systems at EngiNeo Solutions, Gurugram, where I was promoted to Software Engineer – Data in April 2026. I work with Python, Playwright, Requests, BeautifulSoup, FastAPI, Django, Celery, RabbitMQ, Redis, PostgreSQL and AWS.

Some of the work I have delivered:
1. Built data-extraction services for hotel websites fronted by Kasada and Akamai, collecting public data within each site's terms of service and at polite rate limits.
2. Upgraded our in-house data-extraction framework to multi-browser-engine support, so each collector uses the right rendering engine for its target.
3. Built a distributed extraction platform for a US travel client, using Playwright for JavaScript-rendered pages and Requests with BeautifulSoup for HTTP extraction, with Celery and RabbitMQ pipelines.
4. Built hirebeacon.in, my own live crawler across 4,959 company career pages, with idempotent ingestion and a close-out gate that stops a partial crawl from deleting live listings; 336 automated tests.
5. Developed the end-to-end backend for a client travel-aggregator portal and deployed it on AWS (ECR, EKS, CloudWatch, S3).

Please find my resume attached for your reference. I would welcome the opportunity to discuss how I can contribute to [Company].

Regards,
Aman Nikumb
+91 85140 87234 | amannikumbh73@gmail.com
linkedin.com/in/aman-nikumb-6922a6216 | github.com/aman0981
```

### Email for AI Engineer / LLM Engineer / GenAI roles

**Attach** [`../submit/Aman_Nikumb_Resume_AI_Engineer.pdf`](../submit/Aman_Nikumb_Resume_AI_Engineer.pdf)
(Resume C, Python Backend & AI Engineer).

Subject line:
```
Application for [Role] – Aman Nikumb | Python & AI Engineer | LLM Agents, MCP, RAG
```

```
Dear [Name / Hiring Team],

I came across your LinkedIn post about the [Role] opening at [Company] and would like to apply. I am a Python backend engineer with 2 years of experience at EngiNeo Solutions, Gurugram (promoted to Software Engineer – Data in April 2026), and for the past year I have been building production AI and LLM systems. I work with Amazon Bedrock, Claude, the Strands Agents SDK, MCP, pgvector, Python, FastAPI and AWS.

Some of the work I have delivered:
1. Built a multi-agent AI travel concierge on Amazon Bedrock with the Strands Agents SDK: a supervisor routing to booking and customer-support sub-agents, with Claude for reasoning and tool calling.
2. Designed an MCP (Model Context Protocol) tool server with FastMCP, exposing flight, stay, car and payment tools with IAM auth and per-agent tool allow-lists, plus the MCP clients that consume it.
3. Engineered an SSE streaming layer with LLM context compression (large result sets cached in DynamoDB, with only a count exposed to the model) and a text-to-SQL tool that generates validated, read-only DuckDB queries.
4. Built the FastAPI control plane in front of the agent: per-tenant JWT authentication with automatic key rotation, Redis quota token-buckets, usage billing and PCI card-data scanning.
5. Built semantic resume-to-job matching for hirebeacon.in, my live job platform: LLM skill extraction, MiniLM embeddings and pgvector search over about 70,000 listings, with an LLM-generated rationale grounded in the match.

Please find my resume attached for your reference. I would welcome the opportunity to discuss how I can contribute to [Company].

Regards,
Aman Nikumb
+91 85140 87234 | amannikumbh73@gmail.com
linkedin.com/in/aman-nikumb-6922a6216 | github.com/aman0981
```

**Swap lines to match the post:**

| If the post asks for… | Lead with |
|---|---|
| AI agents, agentic AI, multi-agent systems | Line 1 (multi-agent concierge), then line 2 (MCP) |
| MCP, tool calling, function calling | Line 2, then line 1 |
| RAG, vector databases, embeddings, semantic search | Line 5 (the only vector-RAG work in your record) |
| LLM in production, streaming, latency or cost | Line 3 (context compression, SSE) |
| Backend for AI products, API platforms | Line 4 (control plane), then line 1 |

**Never claim these. They aren't in your record:** LangChain, LlamaIndex, LangGraph, CrewAI, the OpenAI SDK,
Pinecone, FAISS, Chroma, Weaviate, fine-tuning, LoRA, vLLM. If a post requires one, say you've built the same pattern
on Bedrock and Strands, and don't claim the tool itself.

**Be ready to split personal from team work.** The concierge was a team project. In interviews, describe your parts
(the control plane, the supervisor and sub-agent wiring, the MCP server and clients, the streaming and context
compression) and not the evaluation framework, memory strategy or scope guard, which others built.

### What changed from your original email, and why

| Your original | Now | Why it matters to the recruiter |
|---|---|---|
| *(no subject)* | "Application for [Role] – Aman Nikumb \| Python Backend \| 2 Yrs Exp" | The subject decides whether it's opened, and which opening it gets filed under. |
| "Dear HR, I hope this message finds you well." | "Dear [Name / Hiring Team], I came across your LinkedIn post about the [Role] opening…" | The inbox preview now shows the role and where you saw it, instead of a pleasantry. Using the poster's name, when the post gives one, shows you read it. |
| "a little over 1 year 4 months … as an Associate Software Engineer" | "2 years … promoted to Software Engineer – Data in April 2026" | The old line undersold you by seven months **and a promotion**. Both are the first things HR screens on. |
| "Designed and Developed robust backend system capable of processing high data volume" | "Built a distributed microservices platform in FastAPI and Django for a US travel client…" | "High data volume" with no number is the kind of claim recruiters discount. A named client and stack read as real work. |
| "Implemented API gateway service and cache service" | Kept, and paired with your real result: **40%+ fewer redundant API calls** | A number turns a task into an achievement. |
| "Developed RBAC Service" | Kept, together with the multi-tenant onboarding and authentication work | Groups your access-control work into one stronger line. |
| "Developed Docker Image for services and Docker-Compose" | Moved into the skills sentence | Containerising services is expected at this level, so it reads better as a skill than an achievement. That frees a slot for the AWS deployment and the 70% result. |
| *(missing)* | AWS deployment; the 70% automation result; hirebeacon.in | Cloud is filtered on in most backend roles. These are your only two employer-side numbers. A live link is proof HR can click. |
| "I am passionate about building clean, efficient, and reliable backend architectures…" | Removed | Every applicant writes it. The achievements list already shows it. |
| "Please find my resume attached for your review…" | Kept, shortened | Polite and expected. |

### Swapping achievements to match the post

If the post asks for something specific, swap one numbered line for the matching proof from the evidence bank below.
Example: if it says "experience with webhooks", replace line 5 with the webhook line. **Keep five lines at most.**

### Evidence bank

| If the post asks for… | Use this line |
|---|---|
| Python, FastAPI, Django, REST APIs, microservices | Built a distributed microservices platform in FastAPI and Django for a US travel client, for automated data aggregation and monitoring. |
| AWS, cloud deployment, Docker, EKS | Developed the end-to-end backend for a client travel-aggregator portal and deployed it on AWS (ECR, EKS, CloudWatch, S3). *(EKS is deployment-level: don't claim cluster administration.)* |
| Celery, RabbitMQ, background jobs, message queues | Built asynchronous task pipelines on Celery and RabbitMQ for distributed background processing. |
| Async Python, asyncio | Built an async FastAPI service (async SQLAlchemy, asyncpg) that ingests SEC EDGAR and EU ESEF filings into one model: 24,852 facts, 135 automated tests. |
| PostgreSQL, SQL, data modelling | Built an Excel-to-JSON-to-PostgreSQL pipeline with parent-child mapping and foreign-key resolution for a Big-4 consulting firm's platform, cutting manual effort by about 70%. |
| Redis, caching, performance, rate limiting | Built an API gateway service and a cache service; Redis caching and rate limiting removed 40%+ of redundant API calls. |
| API security, authentication, JWT | Built a layered API security stack: API keys, IP allow-listing, JWT and CORS. |
| RBAC, access control, multi-tenant, SaaS | Built an RBAC service, and onboarding, authentication and configuration for a multi-tenant architecture. |
| Webhooks, event-driven, real-time | Integrated an event-driven webhook system delivering real-time alerts and job updates to clients. |
| Web scraping, crawling, anti-bot | Built data-extraction services for hotel websites fronted by Kasada and Akamai, collecting public data within each site's terms of service and at polite rate limits. |
| Browser automation, Playwright, JavaScript-rendered sites | Used Playwright for JavaScript-rendered pages and Requests with BeautifulSoup for HTTP extraction, on a distributed platform for a US travel client. *(If the post says Selenium, write Playwright; don't claim Selenium.)* |
| Reverse engineering, APIs, network analysis | Reverse-engineered keyless, undocumented applicant-tracking-system APIs through browser network inspection for hirebeacon.in. |
| ETL, data pipelines, PySpark, Databricks | Build ETL on Databricks with PySpark through bronze, silver and gold Delta Lake layers into Elasticsearch. |
| Elasticsearch, search APIs | Built a streaming API that serves curated data to clients in chunks, with Elasticsearch queries built from each client's filters. |
| Golang *(only when it's one of several languages or "a plus")* | Wrote backend services in Golang alongside the Python stack. |
| Testing, Pytest, code quality | 471 automated tests across two solo projects (336 on HireBeacon, 135 on XBRL Engine). |
| LLM / AI integration | Built resume-to-job matching for hirebeacon.in using LLM skill extraction, MiniLM embeddings and pgvector. |
| Problem solving, DS&A | Solved 200+ LeetCode and HackerRank problems. |

**Never claim these. They aren't in your record:** Scrapy, Kafka, Kubernetes administration, OAuth, Airflow,
Flask, Selenium.

### Follow-up (5–6 working days later, reply in the same thread, once only)

```
Dear [Name / Hiring Team], I am following up on my application for the [Role] opening, sent on [date]. I remain very interested and would be glad to share anything else that helps. Regards, Aman Nikumb
```

### Checklist before you hit send

- [ ] The subject has the role title exactly as the post wrote it.
- [ ] Every [bracket] is filled in, and the company name is spelled correctly.
- [ ] If the post names a person, the greeting uses their name.
- [ ] The achievements are from this file only: no new claims, no "high data volume", no "passionate".
- [ ] `Aman_Nikumb_Resume.pdf` attached (Resume B for ETL or data-pipeline roles).
- [ ] Sent within 48 hours of the post.

### Sending rules

| Rule | Why |
|---|---|
| **Send to the address in the post, within 48 hours, on a weekday morning (9:30–11:00 IST).** | Popular posts draw hundreds of replies within days. Early emails get read before the pile. |
| **If the post also has an "Apply" link or form, use it too.** | Some companies shortlist only from their own system; the email then points HR to an application they can find. |
| **One email per role, personal "To", no BCC.** | Mass mail reads as mass mail. |
| **CTC and notice period: leave them out**, unless the post explicitly asks applicants to state them. Then add one line before the closing: "Current CTC ₹7.5 LPA, notice period 1 month." | Your decision stands, but ignoring an instruction written in the post gets an application set aside. See the [answer bank](../../naukri/04-activity-plan.md). |
| **At most one follow-up.** | A second chase rarely helps. |

### Tracker (copy into a sheet)

| Date sent | Company | Role | Where posted | Email sent to | Version (backend / scraping) | Follow-up due | Status |
|---|---|---|---|---|---|---|---|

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
