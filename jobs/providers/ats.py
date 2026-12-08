"""Public ATS job-board fetchers — key-less, structured, full JD text.

Every fetcher takes a board *slug* and returns a list of `base.normalized_job` records with the
full job description, so matching is accurate (not snippet-guessing). No API key, no scraping,
and these datacenter-friendly JSON APIs are not IP-blocked the way LinkedIn/Google HTML is.

SSRF safety: each fetcher targets a FIXED api host and only interpolates a sanitised slug
(`_safe_slug` / `_safe_label`), so a URL discovered in search results can never redirect a fetch
to an arbitrary host. `parse_ats_url` recognises a board URL and extracts (provider, slug); the
whole discovered URL is never re-fetched.

Confirmed live during planning: Greenhouse, Ashby (full bodies); SmartRecruiters (shape).
Lever / Recruitee coded defensively (every field via .get, failures return []).
"""
from __future__ import annotations

import re
import urllib.parse

from . import base

PER_BOARD_CAP = 300          # most jobs we ingest from a single board
SR_DETAIL_CAP = 40           # SmartRecruiters detail fetches per company (bounded)

# Fixed API hosts (documentation + the allowlist the fetchers honour by construction).
API_HOSTS = {
    "greenhouse": "boards-api.greenhouse.io",
    "ashby": "api.ashbyhq.com",
    "lever": "api.lever.co",
    "smartrecruiters": "api.smartrecruiters.com",
    "recruitee": "{slug}.recruitee.com",
    "workable": "apply.workable.com",
}

_SLUG = re.compile(r"[^A-Za-z0-9._-]")
_LABEL = re.compile(r"[^a-z0-9-]")


def _safe_slug(slug: str) -> str:
    return _SLUG.sub("", (slug or "").strip())


def _safe_label(slug: str) -> str:
    """A strict DNS label for providers (Recruitee) that put the slug in the hostname."""
    return _LABEL.sub("", (slug or "").strip().lower())


def _date(val) -> str | None:
    """Normalise an ISO string or epoch-ms number to a YYYY-MM-DD date, else None."""
    if val is None:
        return None
    if isinstance(val, (int, float)):
        try:
            import datetime as dt
            return dt.datetime.fromtimestamp(val / 1000, dt.timezone.utc).date().isoformat()
        except Exception:
            return None
    s = str(val)
    m = re.match(r"(\d{4}-\d{2}-\d{2})", s)
    return m.group(1) if m else None


# --------------------------------------------------------------------------- Greenhouse
def greenhouse(slug: str) -> list[dict]:
    slug = _safe_slug(slug)
    if not slug:
        return []
    url = f"https://{API_HOSTS['greenhouse']}/v1/boards/{slug}/jobs?content=true"
    data = base.get_json(url)
    jobs = (data or {}).get("jobs") if isinstance(data, dict) else None
    if not isinstance(jobs, list):
        return []
    out = []
    for j in jobs[:PER_BOARD_CAP]:
        loc = (j.get("location") or {})
        out.append(base.normalized_job(
            title=j.get("title") or "",
            company=j.get("company_name") or slug,
            location=(loc.get("name") if isinstance(loc, dict) else "") or "",
            jd_text=base.html_to_text(j.get("content") or ""),
            source_url=j.get("absolute_url") or "",
            source_site="greenhouse",
            source="greenhouse",
            posted_date=_date(j.get("first_published") or j.get("updated_at")),
        ))
    return out


# --------------------------------------------------------------------------- Ashby
def ashby(slug: str) -> list[dict]:
    slug = _safe_slug(slug)
    if not slug:
        return []
    url = f"https://{API_HOSTS['ashby']}/posting-api/job-board/{slug}"
    data = base.get_json(url)
    jobs = (data or {}).get("jobs") if isinstance(data, dict) else None
    if not isinstance(jobs, list):
        return []
    out = []
    for j in jobs[:PER_BOARD_CAP]:
        if j.get("isListed") is False:
            continue
        jd = j.get("descriptionPlain") or base.html_to_text(j.get("descriptionHtml") or "")
        out.append(base.normalized_job(
            title=j.get("title") or "",
            company=j.get("organizationName") or j.get("companyName") or slug,
            location=j.get("location") or "",
            jd_text=jd,
            source_url=j.get("jobUrl") or j.get("applyUrl") or "",
            source_site="ashby",
            source="ashby",
            posted_date=_date(j.get("publishedAt")),
            is_remote=j.get("isRemote"),
        ))
    return out


# --------------------------------------------------------------------------- Lever
def lever(slug: str) -> list[dict]:
    slug = _safe_slug(slug)
    if not slug:
        return []
    url = f"https://{API_HOSTS['lever']}/v0/postings/{slug}?mode=json"
    data = base.get_json(url)
    if not isinstance(data, list):   # a bad slug returns {"ok": false, "error": ...}
        return []
    out = []
    for j in data[:PER_BOARD_CAP]:
        if not isinstance(j, dict):
            continue
        cats = j.get("categories") or {}
        jd = j.get("descriptionPlain") or base.html_to_text(j.get("description") or "")
        extra = j.get("additionalPlain") or base.html_to_text(j.get("additional") or "")
        out.append(base.normalized_job(
            title=j.get("text") or "",
            company=slug,
            location=(cats.get("location") if isinstance(cats, dict) else "") or "",
            jd_text=(jd + "\n" + extra).strip(),
            source_url=j.get("hostedUrl") or j.get("applyUrl") or "",
            source_site="lever",
            source="lever",
            posted_date=_date(j.get("createdAt")),
        ))
    return out


# --------------------------------------------------------------------------- SmartRecruiters
def smartrecruiters(slug: str) -> list[dict]:
    slug = _safe_slug(slug)
    if not slug:
        return []
    host = API_HOSTS["smartrecruiters"]
    data = base.get_json(f"https://{host}/v1/companies/{slug}/postings?limit=100")
    content = (data or {}).get("content") if isinstance(data, dict) else None
    if not isinstance(content, list):
        return []
    out = []
    for i, p in enumerate(content[:PER_BOARD_CAP]):
        if not isinstance(p, dict):
            continue
        loc = p.get("location") or {}
        city = loc.get("city") if isinstance(loc, dict) else ""
        country = loc.get("country") if isinstance(loc, dict) else ""
        remote = bool(loc.get("remote")) if isinstance(loc, dict) else None
        jd = ""
        pid = p.get("id") or p.get("uuid")
        if pid and i < SR_DETAIL_CAP:          # bounded detail fetch for the full JD
            det = base.get_json(f"https://{host}/v1/companies/{slug}/postings/{_safe_slug(str(pid))}")
            jd = _sr_jd(det)
        comp = (p.get("company") or {})
        apply_url = p.get("applyUrl") or (f"https://jobs.smartrecruiters.com/{slug}/{pid}" if pid else "")
        out.append(base.normalized_job(
            title=p.get("name") or "",
            company=(comp.get("name") if isinstance(comp, dict) else "") or slug,
            location=", ".join(x for x in (city, country) if x),
            jd_text=jd or (p.get("name") or ""),
            source_url=apply_url,
            source_site="smartrecruiters",
            source="smartrecruiters",
            posted_date=_date(p.get("releasedDate")),
            is_remote=remote,
        ))
    return out


def _sr_jd(det) -> str:
    if not isinstance(det, dict):
        return ""
    sections = (((det.get("jobAd") or {}).get("sections")) or {})
    if not isinstance(sections, dict):
        return ""
    chunks = []
    for key in ("jobDescription", "qualifications", "additionalInformation"):
        sec = sections.get(key) or {}
        if isinstance(sec, dict) and sec.get("text"):
            chunks.append(base.html_to_text(sec["text"]))
    return "\n\n".join(chunks)


# --------------------------------------------------------------------------- Recruitee
def recruitee(slug: str) -> list[dict]:
    label = _safe_label(slug)
    if not label:
        return []
    url = f"https://{label}.recruitee.com/api/offers/"
    data = base.get_json(url)
    offers = (data or {}).get("offers") if isinstance(data, dict) else None
    if not isinstance(offers, list):
        return []
    out = []
    for o in offers[:PER_BOARD_CAP]:
        if not isinstance(o, dict):
            continue
        loc = ", ".join(x for x in (o.get("city"), o.get("country")) if x)
        out.append(base.normalized_job(
            title=o.get("title") or "",
            company=o.get("company_name") or label,
            location=loc or (o.get("location") or ""),
            jd_text=base.html_to_text(o.get("description") or ""),
            source_url=o.get("careers_url") or o.get("careers_apply_url") or o.get("url") or "",
            source_site="recruitee",
            source="recruitee",
            posted_date=_date(o.get("published_at")),
        ))
    return out


# --------------------------------------------------------------------------- Workable
def workable(slug: str) -> list[dict]:
    slug = _safe_slug(slug)
    if not slug:
        return []
    # Keyless public widget API; ?details=true includes the HTML job description.
    url = f"https://{API_HOSTS['workable']}/api/v1/widget/accounts/{slug}?details=true"
    data = base.get_json(url)
    jobs = (data or {}).get("jobs") if isinstance(data, dict) else None
    if not isinstance(jobs, list):
        return []
    company = (data.get("name") if isinstance(data, dict) else "") or slug
    out = []
    for j in jobs[:PER_BOARD_CAP]:
        if not isinstance(j, dict):
            continue
        locs = j.get("locations") if isinstance(j.get("locations"), list) else []
        loc0 = locs[0] if locs and isinstance(locs[0], dict) else {}
        parts = [loc0.get("city") or j.get("city"),
                 loc0.get("region") or j.get("state"),
                 loc0.get("country") or j.get("country")]
        out.append(base.normalized_job(
            title=j.get("title") or "",
            company=company,
            location=", ".join(x for x in parts if x),
            jd_text=base.html_to_text(j.get("description") or ""),
            source_url=j.get("shortlink") or j.get("url") or j.get("application_url") or "",
            source_site="workable",
            source="workable",
            posted_date=_date(j.get("published_on") or j.get("created_at")),
            is_remote=j.get("telecommuting"),
        ))
    return out


# --------------------------------------------------------------------------- registry + URL parse
FETCHERS = {
    "greenhouse": greenhouse,
    "ashby": ashby,
    "lever": lever,
    "smartrecruiters": smartrecruiters,
    "recruitee": recruitee,
    "workable": workable,
}


def fetch(provider: str, slug: str) -> list[dict]:
    fn = FETCHERS.get(provider)
    return fn(slug) if fn else []


def parse_ats_url(url: str) -> tuple[str, str] | None:
    """Recognise a public board URL and return (provider, slug), else None."""
    try:
        u = urllib.parse.urlsplit(url)
    except ValueError:
        return None
    host = (u.hostname or "").lower()
    parts = [p for p in u.path.split("/") if p]
    if host in ("boards.greenhouse.io", "job-boards.greenhouse.io", "boards.eu.greenhouse.io"):
        # boards.greenhouse.io/<slug>/jobs/<id>; skip /embed/job_board?for=<slug> listing form.
        return ("greenhouse", parts[0]) if parts and parts[0] != "embed" else None
    if host == "jobs.ashbyhq.com":
        return ("ashby", parts[0]) if parts else None
    if host == "jobs.lever.co":
        return ("lever", parts[0]) if parts else None
    if host in ("jobs.smartrecruiters.com", "careers.smartrecruiters.com"):
        return ("smartrecruiters", parts[0]) if parts else None
    if host.endswith(".smartrecruiters.com"):
        sub = host[: -len(".smartrecruiters.com")]
        return ("smartrecruiters", sub) if sub not in ("www", "api", "jobs", "careers") else None
    if host.endswith(".recruitee.com"):
        sub = host[: -len(".recruitee.com")]
        return ("recruitee", sub) if sub not in ("www", "api") else None
    if host == "apply.workable.com":
        # apply.workable.com/<slug>/jobs/view/<id>; skip /j/<shortcode> (carries no slug).
        return ("workable", parts[0]) if parts and parts[0] != "j" else None
    if host.endswith(".workable.com"):
        sub = host[: -len(".workable.com")]
        return ("workable", sub) if sub not in ("www", "apply", "jobs") else None
    return None
