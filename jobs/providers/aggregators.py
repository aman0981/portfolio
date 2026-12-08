"""Aggregator job-search APIs: Adzuna + Jooble (official, India-scoped, key via env).

Each needs a free API key in the environment and is simply skipped when its key is
absent, so the matcher runs with or without them. Every hit becomes a
`base.normalized_job` record that flows into the same job-key dedup + match + digest
as every other source. Results are untrusted data: we read fields only and never
follow a link found inside one.

Env (all optional):
  ADZUNA_APP_ID, ADZUNA_APP_KEY   free at developer.adzuna.com
  JOOBLE_API_KEY                  free at jooble.org/api/about
"""
from __future__ import annotations

import os
import re

import requests

from . import base
from .serper import ROLE_PHRASES  # reuse the three resumes' role query phrases

REQUEST_TIMEOUT = 30
RESULTS_PER_PAGE = 50


def _date(val) -> str | None:
    if not val:
        return None
    m = re.match(r"(\d{4}-\d{2}-\d{2})", str(val))
    return m.group(1) if m else None


# --------------------------------------------------------------------------- Adzuna
def adzuna(phrases=ROLE_PHRASES) -> list[dict]:
    app_id = os.environ.get("ADZUNA_APP_ID", "").strip()
    app_key = os.environ.get("ADZUNA_APP_KEY", "").strip()
    if not app_id or not app_key:
        return []
    out: list[dict] = []
    for phrase in phrases:
        params = {
            "app_id": app_id,
            "app_key": app_key,
            "what": phrase,
            "results_per_page": RESULTS_PER_PAGE,
            "content-type": "application/json",
        }
        try:
            resp = requests.get("https://api.adzuna.com/v1/api/jobs/in/search/1",
                                params=params, timeout=REQUEST_TIMEOUT)
        except requests.RequestException as e:
            print(f"::   adzuna failed ({phrase!r}): {e}")
            continue
        if resp.status_code != 200:
            print(f"::   adzuna {resp.status_code} for {phrase!r}: {resp.text[:120]}")
            continue
        try:
            data = resp.json()
        except ValueError:
            continue
        results = data.get("results") if isinstance(data, dict) else None
        if not isinstance(results, list):
            continue
        for r in results:
            if not isinstance(r, dict):
                continue
            comp = r.get("company") or {}
            loc = r.get("location") or {}
            out.append(base.normalized_job(
                title=r.get("title") or "",
                company=(comp.get("display_name") if isinstance(comp, dict) else "") or "",
                location=(loc.get("display_name") if isinstance(loc, dict) else "") or "",
                jd_text=r.get("description") or "",
                source_url=r.get("redirect_url") or "",
                source_site="adzuna",
                source="adzuna",
                posted_date=_date(r.get("created")),
            ))
    return out


# --------------------------------------------------------------------------- Jooble
def jooble(phrases=ROLE_PHRASES) -> list[dict]:
    key = os.environ.get("JOOBLE_API_KEY", "").strip()
    if not key:
        return []
    url = f"https://jooble.org/api/{key}"
    out: list[dict] = []
    for phrase in phrases:
        try:
            resp = requests.post(url, json={"keywords": phrase, "location": "India"},
                                 timeout=REQUEST_TIMEOUT)
        except requests.RequestException as e:
            print(f"::   jooble failed ({phrase!r}): {e}")
            continue
        if resp.status_code != 200:
            print(f"::   jooble {resp.status_code} for {phrase!r}: {resp.text[:120]}")
            continue
        try:
            data = resp.json()
        except ValueError:
            continue
        jobs = data.get("jobs") if isinstance(data, dict) else None
        if not isinstance(jobs, list):
            continue
        for j in jobs:
            if not isinstance(j, dict):
                continue
            out.append(base.normalized_job(
                title=j.get("title") or "",
                company=j.get("company") or "",
                location=j.get("location") or "",
                jd_text=base.html_to_text(j.get("snippet") or ""),
                source_url=j.get("link") or "",
                source_site="jooble",
                source="jooble",
                posted_date=_date(j.get("updated")),
            ))
    return out


def fetch_all() -> list[dict]:
    """Run every configured aggregator; each skips itself when its key is absent."""
    records: list[dict] = []
    for name, fn in (("adzuna", adzuna), ("jooble", jooble)):
        try:
            got = fn()
        except Exception as e:   # noqa: BLE001 — one source must never abort the run
            print(f"::   {name} aggregator failed: {e}")
            continue
        if got:
            print(f"::   {name} -> {len(got)} jobs")
            records.extend(got)
    return records
