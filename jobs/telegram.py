"""Post the matched-job digest to a Telegram channel via the Bot API.

The bot (created with @BotFather) must be an ADMIN of the target channel. We send with
parse_mode=HTML and escape all job-derived text, so odd characters in titles never break
a message. Long digests are split into multiple messages under Telegram's 4096-char limit.

Env:
  TELEGRAM_BOT_TOKEN   from @BotFather
  TELEGRAM_CHAT_ID     @channelusername (public) or -100xxxxxxxxxx (private channel)
"""
from __future__ import annotations

import html
import os
import re
import time
import urllib.parse

import requests

API = "https://api.telegram.org/bot{token}/sendMessage"
MAX_LEN = 3800          # headroom under Telegram's 4096 hard limit
REQUEST_TIMEOUT = 30
EXCERPT_LEN = 140       # chars of JD text shown on a card

_LI_PEOPLE = "https://www.linkedin.com/search/results/people/?keywords="
_SENIORITY = re.compile(r"\b(senior|sr|junior|jr|lead|principal|staff|intern|i{1,3}|ii|iii)\b", re.I)


# Emoji band, keyed off the JobMatch band (Strong/Good/Weak).
def _band_emoji(band: str) -> str:
    return {"Strong": "\U0001F7E2", "Good": "\U0001F7E1"}.get(band, "\U0001F7E0")


def _esc(s: str) -> str:
    return html.escape(str(s), quote=False)


def _attr(s: str) -> str:
    """Escape a value for use inside a double-quoted HTML attribute (href)."""
    return html.escape(str(s), quote=True)


def _excerpt(jd: str) -> str:
    """A short, single-line JD snippet for the card."""
    s = re.sub(r"\s+", " ", (jd or "")).strip()
    if len(s) <= EXCERPT_LEN:
        return s
    cut = s[:EXCERPT_LEN].rsplit(" ", 1)[0]
    return cut + "…"


def _role_keyword(title: str) -> str:
    """A short role phrase for the peer-search link (drops seniority words)."""
    words = [w for w in _SENIORITY.sub(" ", title or "").split() if w]
    return " ".join(words[:3]).strip() or (title or "").strip()


def _referral_links(company: str, title: str) -> list[str]:
    """Two LinkedIn people-search links (recruiter + role peer). Links only — never scraped."""
    if not company:
        return []
    recruiter = _LI_PEOPLE + urllib.parse.quote(f"{company} recruiter")
    peer = _LI_PEOPLE + urllib.parse.quote(f"{company} {_role_keyword(title)}".strip())
    return [f'\U0001F91D <a href="{_attr(recruiter)}">Find a recruiter</a> · '
            f'<a href="{_attr(peer)}">team peer</a>']


def format_job(job: dict, m) -> str:
    """One HTML card for a matched job. `m` is a match.JobMatch."""
    title = _esc(job.get("title") or "Untitled role")
    company = _esc(job.get("company") or "")
    where = _esc(job.get("location") or ("Remote" if job.get("is_remote") else ""))

    header = (f"{_band_emoji(m.band)} <b>{m.score}%</b> · {_esc(m.band)} · "
              f"{_esc(m.variant)} ({_esc(_variant_name(m.variant))})")
    line2 = f"<b>{title}</b>" + (f" — {company}" if company else "")
    src = job.get("source") or job.get("source_site") or ""
    meta_bits = [b for b in (where, _esc(src)) if b]
    meta = " · ".join(meta_bits)
    matched = ", ".join(_esc(k) for k in m.matched[:10]) if m.matched else "—"
    excerpt = _esc(_excerpt(job.get("jd_text") or ""))
    url = job.get("source_url") or ""
    link = f'<a href="{_attr(url)}">Apply / View</a>' if url else ""

    lines = [header, line2]
    if meta:
        lines.append(f"\U0001F30D {meta}")
    lines.append(f"\U0001F9E9 {matched}")
    if excerpt:
        lines.append(f"\U0001F4DD {excerpt}")
    if link:
        lines.append(link)
    lines.extend(_referral_links(job.get("company") or "", job.get("title") or ""))
    return "\n".join(lines)


def _variant_name(v: str) -> str:
    return {"A": "Backend+Scraping", "B": "Backend+Data", "C": "Backend+AI"}.get(v, v)


def build_messages(cards: list[str], header: str) -> list[str]:
    """Pack cards into as few messages as possible under MAX_LEN."""
    messages: list[str] = []
    buf = header
    for card in cards:
        candidate = f"{buf}\n\n{card}" if buf else card
        if len(candidate) > MAX_LEN and buf:
            messages.append(buf)
            buf = card
        else:
            buf = candidate
    if buf:
        messages.append(buf)
    return messages


def send(messages: list[str]) -> None:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat_id:
        raise SystemExit("ERROR: TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID not set")
    url = API.format(token=token)
    for i, text in enumerate(messages):
        resp = requests.post(
            url,
            json={
                "chat_id": chat_id,
                "text": text,
                "parse_mode": "HTML",
                "disable_web_page_preview": True,
            },
            timeout=REQUEST_TIMEOUT,
        )
        if resp.status_code != 200:
            raise SystemExit(f"ERROR: Telegram sendMessage failed ({resp.status_code}): {resp.text}")
        if i + 1 < len(messages):
            time.sleep(1.2)   # stay well under Telegram's per-channel rate limit
