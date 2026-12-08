"""Discover jobs across public ATS APIs + LinkedIn (via Serper), returning a de-duplicated
list of normalized records, each with a canonical job-key `id`.

Sources (each wrapped so one failing source never aborts the run):
  1. companies.txt — optional seed of ATS boards polled directly (costs no Serper budget).
  2. Serper — Google results for the role phrases:
       * LinkedIn hits  -> title+snippet records (link-only, never scraped).
       * ATS-board hits -> parsed to (provider, slug); each board is then fetched ONCE in full.
A full-JD ATS record beats a LinkedIn snippet when both map to the same job-key.

Env:
  SERPER_API_KEY   required for LinkedIn + ATS discovery (ATS APIs themselves need no key)
"""
from __future__ import annotations

import urllib.parse
from pathlib import Path

import jobkey
from providers import aggregators, ats, base, serper

COMPANIES_FILE = Path(__file__).resolve().parent / "companies.txt"


def _host(url: str) -> str:
    try:
        return (urllib.parse.urlsplit(url).hostname or "").lower()
    except ValueError:
        return ""


def _load_companies() -> list[tuple[str, str]]:
    """companies.txt: one `provider:slug` per line (# comments and blanks ignored)."""
    out: list[tuple[str, str]] = []
    try:
        text = COMPANIES_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        return out
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        prov, slug = line.split(":", 1)
        prov, slug = prov.strip().lower(), slug.strip()
        if prov in ats.FETCHERS and slug:
            out.append((prov, slug))
    return out


def _parse_linkedin_title(s: str) -> tuple[str, str, str]:
    """Best-effort (company, title, location) from a LinkedIn Google result title."""
    if " hiring " in s:                       # "Company hiring Role in City, Country"
        company, rest = s.split(" hiring ", 1)
        if " in " in rest:
            title, location = rest.rsplit(" in ", 1)
        else:
            title, location = rest, ""
        return company.strip(), title.strip(), location.strip()
    if " - " in s:                            # "Role - Company - City" / "Role - Company"
        parts = [p.strip() for p in s.split(" - ")]
        return (parts[1] if len(parts) > 1 else "",
                parts[0],
                parts[2] if len(parts) > 2 else "")
    return "", s, ""


def _linkedin_record(hit: dict) -> dict | None:
    link = hit["link"]
    if "/jobs/view/" not in link:             # only real postings, not search/listing pages
        return None
    title_raw = (hit.get("title") or "").split(" | LinkedIn")[0].strip()
    company, title, location = _parse_linkedin_title(title_raw)
    return base.normalized_job(
        title=title or title_raw,
        company=company,
        location=location,
        jd_text=hit.get("snippet") or "",
        source_url=link,
        source_site="linkedin",
        source="linkedin",
    )


def fetch_jobs(limit: int = 0, use_serper: bool = True, **_ignore) -> list[dict]:
    records: list[dict] = []
    boards: set[tuple[str, str]] = set()

    # 1. Seed boards (direct, no Serper budget).
    boards.update(_load_companies())

    # 2. Serper discovery + LinkedIn.
    if use_serper and serper.have_key():
        try:
            hits = serper.search(serper.build_queries())
        except SystemExit as e:
            print(f":: {e}")
            hits = []
        print(f":: serper returned {len(hits)} hits")
        for h in hits:
            if "linkedin." in _host(h["link"]):
                rec = _linkedin_record(h)
                if rec:
                    records.append(rec)
            else:
                parsed = ats.parse_ats_url(h["link"])
                if parsed:
                    boards.add(parsed)
    elif use_serper:
        print(":: SERPER_API_KEY not set — using companies.txt seed boards only")

    # 3. Fetch each discovered/seeded board once, in full.
    print(f":: fetching {len(boards)} ATS board(s)")
    for prov, slug in sorted(boards):
        try:
            got = ats.fetch(prov, slug)
        except Exception as e:   # noqa: BLE001 — one board must never abort the run
            print(f"::   {prov}:{slug} failed: {e}")
            continue
        if got:
            print(f"::   {prov}:{slug} -> {len(got)} jobs")
            records.extend(got)

    # 3b. Aggregator APIs (Adzuna / Jooble) — each self-skips when its key is unset.
    records.extend(aggregators.fetch_all())

    # 4. Assign canonical job-key + de-duplicate (keep the record with the fuller JD).
    by_key: dict[str, dict] = {}
    for r in records:
        r["id"] = jobkey.make_key(r.get("company", ""), r.get("title", ""), r.get("source_url", ""))
        prev = by_key.get(r["id"])
        if prev is None or len(r.get("jd_text") or "") > len(prev.get("jd_text") or ""):
            by_key[r["id"]] = r
    jobs = list(by_key.values())
    print(f":: {len(jobs)} unique jobs after de-dup")
    return jobs[:limit] if limit and limit > 0 else jobs
