"""Canonical, collision-resistant job key for cross-run / cross-source de-duplication.

A job seen on LinkedIn (via Google) and the *same* job on its ATS board must collapse to ONE
key, so the daily digest never posts it twice. The key is therefore a pure function of
(company, title) — never the URL, which differs between sources — with the posting URL used
only as a fallback when company/title are missing.

Inspired by ai-job-search's tools/job_key.py: slugify, length-cap, and disambiguate the cap
with a short hash of the *full* slug, so a truncated long title stays stable across runs and
two different long titles never collide.
"""
from __future__ import annotations

import hashlib
import re

_NON = re.compile(r"[^a-z0-9]+")
_MAX = 80  # cap on the human-readable slug before the hash suffix


def _slug(s: str) -> str:
    return _NON.sub("-", (s or "").strip().lower()).strip("-")


def _short_hash(s: str) -> str:
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:8]


def _url_core(url: str) -> str:
    """Host+path of a URL, lowercased, without scheme/query/fragment/trailing slash."""
    s = (url or "").split("#", 1)[0].split("?", 1)[0]
    s = re.sub(r"^https?://", "", s, flags=re.I).rstrip("/").lower()
    return s


def make_key(company: str, title: str, url: str = "") -> str:
    """Stable key for a posting. Pure function of company+title; URL only as a fallback.

    The same role from LinkedIn and from its ATS board collapses to one key (URLs differ but
    company+title match). Two genuinely different same-title reqs at one company also collapse,
    which is intentional for a personal digest (you apply once).
    """
    c, t = _slug(company), _slug(title)
    if c and t:
        base = f"{c}__{t}"
        human = base if len(base) <= _MAX else base[:_MAX].rstrip("-")
        return f"{human}~{_short_hash(base)}"  # hash of the FULL slug disambiguates the cap
    core = _url_core(url)
    if core:
        slugged = _slug(core)
        return f"url-{slugged}" if len(slugged) <= _MAX else f"url~{_short_hash(core)}"
    return "unknown~" + _short_hash(f"{company}|{title}|{url}")
