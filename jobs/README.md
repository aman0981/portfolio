# Job Matcher → Telegram

A daily, deterministic job-alert service. It discovers openings from **public ATS APIs** and
**LinkedIn** (via Google), scores each against your **three résumé variants**
(A = Backend+Scraping, B = Backend+Data, C = Backend+AI), and posts the new, strong,
India-applicable matches to a **Telegram channel**. Runs on a GitHub Action once a day.

No embeddings, no LLM — just whole-word keyword/skill matching against the résumé profiles in
[`profiles.py`](profiles.py), so the match % reflects **genuine fit**, not inflated overlap.

## How it works

```
companies.txt (seed ATS boards) ─┐
Serper (Google):                 ├─► fetch.py ─► job-key dedup ─► match.py (A/B/C, bands,
  • LinkedIn  → title+snippet     │              (jobkey.py)        location gate, title signal)
  • ATS board → (provider, slug) ─┘                               │
public ATS JSON (full JD text) ◄──────── providers/ats.py ────────┘
                                                                   ▼
                              run.py: blocklist + per-source precision gate
                                                                   ▼
                                     telegram.py (digest) ─► state/seen_jobs.json (committed)
```

- **`providers/ats.py`** — key-less public ATS fetchers: **Greenhouse, Ashby, Lever,
  SmartRecruiters, Recruitee, Workable**. Each returns the **full job description**, so matching is
  accurate instead of guessing from a snippet. These JSON APIs need no API key and aren't
  IP-blocked the way LinkedIn/Google HTML is.
- **`providers/aggregators.py`** — optional official job-search APIs, **Adzuna** and **Jooble**
  (India-scoped, free keys via env). They legitimately surface Indeed/Naukri-style listings; each
  self-skips when its key is unset. (We deliberately do **not** scrape Naukri/Indeed/Instahyre/
  LinkedIn with account logins — ToS violation and account-ban risk.)
- **`providers/serper.py`** — runs Google queries (via [Serper.dev](https://serper.dev)) for
  your role phrases, over `site:linkedin.com/jobs` **and** the ATS boards. LinkedIn hits become
  snippet matches (link-only, never scraped); ATS hits are parsed to `(provider, slug)` and the
  whole board is then read via its structured API.
- **`fetch.py`** — orchestrates the sources, assigns each job a **canonical job-key** (`jobkey.py`,
  a pure function of company+title) and de-duplicates — so the same role seen on LinkedIn *and*
  on its ATS board posts **once** (the full-JD copy wins).
- **`match.py`** — `score = 100 · (0.75·required-coverage + 0.25·preferred-coverage)` per variant;
  the best variant is the résumé to send. Also emits a **band** (Strong/Good/Weak), a
  **title-signal** flag, and a **light India/remote location gate**.
- **`run.py`** — applies the **blocklist** and a **per-source precision gate**, then posts.
- **`state.py`** — `state/seen_jobs.json` remembers posted jobs (pruned after 60 days). The
  Action commits it back each run.
- **`telegram.py`** — posts an HTML digest (split under Telegram's size limit), each card with a
  JD excerpt, matched keywords, the apply link, and two **referral** LinkedIn people-search links.

## Precision — "only what's worth applying to"

Full-JD ATS jobs score reliably, so they're held to a **high bar** (default **45%**). LinkedIn
snippets under-score (sparse text), so they use a **lower bar** (default **20%**) **and** must
actually name a matching role title (`title_signal`). Every job also passes a **location gate**
(India / remote / unspecified kept; clearly-foreign onsite dropped). Net effect: the digest is a
short, strong shortlist, not a firehose.

## One-time setup

### 1. Create the Telegram bot + channel
1. In Telegram, message **@BotFather** → `/newbot` → copy the **bot token**.
2. Create a **channel** (new message → New Channel). Public is easiest.
3. Open the channel → **Administrators** → **Add Admin** → add your bot → give it "Post Messages".
4. The **chat id**:
   - Public channel: use `@yourchannelusername`.
   - Private channel: forward a channel post to **@userinfobot**, or call
     `https://api.telegram.org/bot<TOKEN>/getUpdates` after posting once; the id looks like
     `-100xxxxxxxxxx`.

### 2. Get a Serper.dev key (free)
Sign up at **https://serper.dev** → copy your API key. The free tier (~2,500 queries) is ample:
this service uses ~18 queries/run (~540/month). **The ATS APIs need no key.**

### 3. Add GitHub Secrets
Repo → **Settings → Secrets and variables → Actions → New repository secret**. Add three:

| Secret | Value | Where to get it |
|---|---|---|
| `SERPER_API_KEY` | your Serper key | https://serper.dev dashboard |
| `TELEGRAM_BOT_TOKEN` | from @BotFather | step 1 |
| `TELEGRAM_CHAT_ID` | `@channel` or `-100…` | step 1 |

> No Supabase/HireBeacon secrets any more, and **no keys for the ATS boards** — Greenhouse,
> Ashby, Lever, SmartRecruiters, Recruitee and Workable all serve these job feeds publicly.
>
> **Optional** aggregator keys broaden coverage with Indeed/Naukri-style India listings: add
> `ADZUNA_APP_ID` + `ADZUNA_APP_KEY` (free at developer.adzuna.com) and/or `JOOBLE_API_KEY`
> (free at jooble.org/api/about). Absent → those sources simply skip.

### 4. Done
The workflow [`.github/workflows/job-matcher.yml`](../.github/workflows/job-matcher.yml) runs daily
at **09:00 IST**. Trigger it by hand from the **Actions** tab → *job-matcher* → **Run workflow**
(tick *dry run* to preview without posting).

## Local testing

```bash
pip install -r jobs/requirements.txt
cd jobs

# Full discovery (needs SERPER_API_KEY); nothing is posted, state untouched:
export SERPER_API_KEY=<your-key>
python run.py --dry-run

# ATS seed boards only — no Serper key needed (uses companies.txt):
python run.py --dry-run --no-serper

# Loosen/tighten the bars:
python run.py --dry-run --threshold 40 --linkedin-threshold 25
```

`--dry-run` never posts and never touches `seen_jobs.json`. Drop it (and set the two `TELEGRAM_*`
vars) to post for real.

## Tuning

| Knob | Env / file | Default | Effect |
|---|---|---|---|
| ATS match bar | `MATCH_THRESHOLD` | `45` | Min % for a full-JD (ATS) job to post. Raise for fewer/stronger. |
| LinkedIn bar | `LINKEDIN_THRESHOLD` | `20` | Min % for a snippet-only LinkedIn job (also needs a title hit). Set very high to effectively mute LinkedIn and keep ATS-only precision. |
| Fetch cap | `MAX_FETCH` | `0` | 0 = no cap on jobs considered per run. |
| Seed boards | [`companies.txt`](companies.txt) | empty | `provider:slug` per line — scan these ATS boards directly every run, no Serper budget. |
| Blocklist | [`blocklist.txt`](blocklist.txt) | empty | Company name or domain per line — suppressed from the digest (a filter, never a scoring input). |

Adjust the résumé keyword profiles in [`profiles.py`](profiles.py) as your skills evolve.

### Adding a company to scan directly
Find its board URL (e.g. `https://boards.greenhouse.io/razorpay` or
`https://jobs.ashbyhq.com/postman`) and add the provider + slug to `companies.txt`:

```text
greenhouse:razorpay
ashby:postman
lever:zomato
```

## Security & limitations
- **SSRF-safe.** The ATS fetchers target **fixed API hosts** and only interpolate a sanitised
  slug — a URL found in search results can never redirect a fetch to an arbitrary host, and the
  discovered URL itself is never re-fetched.
- **Trust boundary.** Search results and JD text are **untrusted third-party data**: matching is
  pure string work, we never execute instructions found in a posting, and we never follow a link
  found *inside* a JD (only the posting's own canonical URL is stored).
- **LinkedIn is link-only.** We surface LinkedIn postings matched on Google snippets and link out;
  we never scrape LinkedIn pages (keeps it reliable and within bounds). Snippet matches score
  lower than full-JD ATS matches — the card's **source label** makes the distinction visible.
- **Coverage.** Serper discovery only sees ATS boards Google has indexed; `companies.txt` covers
  any board directly. Workday / BambooHR / Teamtailor are per-tenant or keyed — added later via the
  same provider pattern.
- **Freshness** is approximate (`qdr:m` + each board's posted date when present), not "posted today".
- Deterministic keyword fit is a strong signal, **not** a human read — the digest is a shortlist to
  review, not an auto-apply.
```
