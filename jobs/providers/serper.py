"""Serper.dev SERP provider: Google results for LinkedIn jobs + ATS-board discovery.

One POST per query to https://google.serper.dev/search (needs SERPER_API_KEY). Two query groups
per role phrase:
  - LinkedIn:  "<phrase>" site:linkedin.com/jobs <loc>   -> kept as title+snippet matches
  - ATS:       "<phrase>" (site:boards.greenhouse.io OR site:jobs.ashbyhq.com OR ...) <loc>
               -> board URLs we parse to (provider, slug) and read structured JSON from
India-biased (gl=in) and recency-biased (tbs=qdr:w). Results are untrusted data: we read a
hit's title/snippet/link only and never follow links found inside a snippet.
"""
from __future__ import annotations

import os

import requests

ENDPOINT = "https://google.serper.dev/search"
REQUEST_TIMEOUT = 30

# Role phrases from the three resume variants' target titles (docs/resume/jd-research/*).
ROLE_PHRASES = (
    # C — Backend + AI
    "ai engineer python", "llm engineer", "generative ai engineer", "machine learning engineer python",
    # B — Backend + Data
    "python data engineer", "etl engineer python",
    # A — Backend + Scraping / core backend
    "python backend engineer", "python developer", "web scraping engineer",
)

LINKEDIN_SITE = "site:linkedin.com/jobs"
ATS_SITES = ("site:boards.greenhouse.io", "site:jobs.ashbyhq.com", "site:jobs.lever.co",
             "site:jobs.smartrecruiters.com", "site:recruitee.com", "site:apply.workable.com")
LOCATION = "india"
# Recency bias. Past month (not week) gives a daily run a fuller pool; dedup
# (jobs/state) prevents reposts. Override with SERPER_FRESHNESS (e.g. qdr:w, or "").
FRESHNESS = os.environ.get("SERPER_FRESHNESS", "qdr:m").strip()


def build_queries() -> list[str]:
    ats_clause = "(" + " OR ".join(ATS_SITES) + ")"
    qs: list[str] = []
    for p in ROLE_PHRASES:
        qs.append(f'"{p}" {LINKEDIN_SITE} {LOCATION}')
        qs.append(f'"{p}" {ats_clause} {LOCATION}')
    return qs


def have_key() -> bool:
    return bool(os.environ.get("SERPER_API_KEY", "").strip())


def search(queries, *, num: int = 20, freshness: str = FRESHNESS) -> list[dict]:
    """Run each query; return raw hits as {title, snippet, link}. Per-query failures are logged."""
    key = os.environ.get("SERPER_API_KEY", "").strip()
    if not key:
        raise SystemExit("ERROR: SERPER_API_KEY is not set (needed for LinkedIn + ATS discovery)")
    headers = {"X-API-KEY": key, "Content-Type": "application/json"}
    hits: list[dict] = []
    for q in queries:
        body = {"q": q, "num": num, "gl": "in", "hl": "en"}
        if freshness:
            body["tbs"] = freshness
        try:
            resp = requests.post(ENDPOINT, json=body, headers=headers, timeout=REQUEST_TIMEOUT)
        except requests.RequestException as e:
            print(f"::   serper query failed ({q!r}): {e}")
            continue
        if resp.status_code != 200:
            print(f"::   serper {resp.status_code} for {q!r}: {resp.text[:120]}")
            continue
        try:
            data = resp.json()
        except ValueError:
            continue
        organic = (data.get("organic") or []) if isinstance(data, dict) else []
        for r in organic:
            link = r.get("link") or ""
            if link:
                hits.append({"title": r.get("title") or "", "snippet": r.get("snippet") or "",
                             "link": link})
    return hits
