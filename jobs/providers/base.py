"""Shared types/helpers for job-source providers.

- `normalized_job(...)` is the one record shape every provider emits.
- `html_to_text(...)` reduces an HTML JD body to plain text with the stdlib only (no bs4):
  matching is whole-word over a normalised blob, so rough text is entirely sufficient.
- `get_json(...)` is a small, resilient GET used by the ATS fetchers; it never raises — a
  failed source returns None so the orchestrator can log one line and carry on.
"""
from __future__ import annotations

import html as _html
import http.client
import json
import re
import urllib.error
import urllib.request
from html.parser import HTMLParser

USER_AGENT = "job-matcher/2.0 (+https://github.com/; personal job digest)"
REQUEST_TIMEOUT = 25

_BLOCK = {"p", "br", "li", "div", "tr", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6", "section"}


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip = 0
        self.parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self._skip += 1
        elif tag in _BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self._skip:
            self._skip -= 1
        elif tag in _BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self._skip:
            self.parts.append(data)


def html_to_text(s: str) -> str:
    """Best-effort HTML → readable plain text. Handles HTML-escaped HTML (Greenhouse)."""
    if not s:
        return ""
    txt = s
    # Some ATS APIs return HTML that is itself HTML-escaped ("&lt;p&gt;...").
    if "<" not in txt and ("&lt;" in txt or "&gt;" in txt):
        txt = _html.unescape(txt)
    try:
        p = _TextExtractor()
        p.feed(txt)
        out = "".join(p.parts)
    except Exception:
        out = re.sub(r"<[^>]+>", " ", txt)
    out = _html.unescape(out)
    out = re.sub(r"[ \t ]+", " ", out)
    out = re.sub(r"\n[ \t]*", "\n", out)
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out.strip()


def get_json(url: str, *, headers: dict | None = None, timeout: int = REQUEST_TIMEOUT):
    """GET and parse JSON. Returns the parsed object, or None on any failure (never raises)."""
    req = urllib.request.Request(url, method="GET")
    req.add_header("User-Agent", USER_AGENT)
    req.add_header("Accept", "application/json")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (fixed hosts)
            raw = resp.read()
        return json.loads(raw.decode("utf-8", "replace"))
    except (urllib.error.URLError, TimeoutError, ValueError, OSError,
            http.client.HTTPException):
        return None


def normalized_job(
    *,
    title: str,
    company: str = "",
    location: str = "",
    jd_text: str = "",
    source_url: str = "",
    source_site: str = "",
    source: str = "",
    posted_date=None,
    is_remote=None,
    id: str = "",
) -> dict:
    """The single record shape every provider returns. `id` is filled by fetch.py (job-key)."""
    return {
        "id": id,
        "title": (title or "").strip(),
        "company": (company or "").strip(),
        "location": (location or "").strip(),
        "jd_text": jd_text or "",
        "source_url": source_url or "",
        "source_site": source_site or "",
        "source": source or "",
        "posted_date": posted_date,
        "is_remote": is_remote,
    }
