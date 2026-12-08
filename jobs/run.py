"""Daily job-matcher: discover jobs from public ATS APIs + LinkedIn (via Serper), score each
against the three resume variants, and post new, strong, India-applicable matches to Telegram.

Deterministic and dependency-light (requests only). Designed to run from a GitHub Action once
a day, but runnable locally with --dry-run for testing.

Usage:
  python jobs/run.py                 # discover, match, post new matches, update state
  python jobs/run.py --dry-run       # print the digest; do NOT post and do NOT touch state
  python jobs/run.py --dry-run --limit 200 --threshold 40
  python jobs/run.py --no-dedup      # ignore the seen-state (useful for a first manual run)
  python jobs/run.py --no-serper     # ATS seed boards only (companies.txt), no Serper budget

Env (see jobs/README.md):
  SERPER_API_KEY                                  (required unless --no-serper; ATS APIs need no key)
  TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID            (required unless --dry-run)
  MATCH_THRESHOLD      default 45   (min % for a full-JD / ATS job to post; a title hit posts from 35)
  LINKEDIN_THRESHOLD   default 20   (min % for a snippet-only LinkedIn job; also needs a title hit)
  MAX_FETCH            default 0    (0 = no cap on jobs considered)
  NOTIFY_EMPTY         default on   (post a one-line heartbeat when 0 matches; set 0 to silence)
  SERPER_FRESHNESS     default qdr:m (Serper recency window; qdr:w = past week, "" = any time)
  ADZUNA_APP_ID, ADZUNA_APP_KEY                   (optional; Adzuna aggregator, free dev key)
  JOOBLE_API_KEY                                  (optional; Jooble aggregator, free key)
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import fetch
import match as matcher
import state as state_mod
import telegram

BLOCKLIST_FILE = Path(__file__).resolve().parent / "blocklist.txt"

# UTF-8 console on Windows (emoji in output) — mirrors docs/resume/tools/pdf_check.py.
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")
    except Exception:
        pass


def _int_env(name: str, default: int) -> int:
    try:
        return int(os.environ.get(name, "").strip() or default)
    except ValueError:
        return default


def _bool_env(name: str, default: bool) -> bool:
    v = os.environ.get(name, "").strip().lower()
    if v in ("1", "true", "yes", "on"):
        return True
    if v in ("0", "false", "no", "off"):
        return False
    return default


def _load_blocklist() -> list[str]:
    """blocklist.txt: one company name or domain per line (# comments / blanks ignored)."""
    try:
        text = BLOCKLIST_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    out = []
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip().lower()
        if line:
            out.append(line)
    return out


def _blocked(job: dict, blocklist: list[str]) -> bool:
    company = (job.get("company") or "").lower()
    url = (job.get("source_url") or "").lower()
    for entry in blocklist:
        if entry and (entry in company or entry in url):
            return True
    return False


def _accepted(job: dict, m, ats_thresh: int, li_thresh: int) -> bool:
    """Precision gate: a strong fit, or a clear role-title match at a decent score."""
    if not matcher.location_ok(job):
        return False
    if (job.get("source") or "") == "linkedin":
        # Thin snippets must clear a lower bar AND actually name a matching role title.
        return m.score >= li_thresh and m.title_signal
    # Full-JD ATS jobs: the high bar, OR the right role (a title hit) at the Good band.
    return m.score >= ats_thresh or (m.score >= matcher.GOOD_MIN and m.title_signal)


def main() -> int:
    ap = argparse.ArgumentParser(description="Match ATS + LinkedIn jobs to Aman's resumes, post to Telegram.")
    ap.add_argument("--dry-run", action="store_true", help="print the digest; don't post or update state")
    ap.add_argument("--no-dedup", action="store_true", help="ignore the seen-state (re-consider every job)")
    ap.add_argument("--no-serper", action="store_true", help="skip Serper; poll companies.txt boards only")
    ap.add_argument("--threshold", type=int, default=_int_env("MATCH_THRESHOLD", 45),
                    help="min %% for an ATS (full-JD) job to post (default 45)")
    ap.add_argument("--linkedin-threshold", type=int, default=_int_env("LINKEDIN_THRESHOLD", 20),
                    help="min %% for a LinkedIn snippet job (default 20; also needs a title hit)")
    ap.add_argument("--limit", type=int, default=_int_env("MAX_FETCH", 0), help="cap jobs considered (0=all)")
    a = ap.parse_args()

    print(":: discovering jobs (ATS APIs + LinkedIn) ...")
    jobs = fetch.fetch_jobs(limit=a.limit, use_serper=not a.no_serper)
    print(f":: considering {len(jobs)} jobs")

    blocklist = _load_blocklist()
    seen = {} if a.no_dedup else state_mod.load_seen()

    results: list[tuple[dict, matcher.JobMatch]] = []
    n_blocked = 0
    for job in jobs:
        jid = str(job.get("id") or job.get("source_url") or "")
        if not jid:
            continue
        if not a.no_dedup and state_mod.is_seen(seen, jid):
            continue
        if _blocked(job, blocklist):
            n_blocked += 1
            continue
        m = matcher.match_job(job)
        if _accepted(job, m, a.threshold, a.linkedin_threshold):
            results.append((job, m))

    # Strongest matches first.
    results.sort(key=lambda r: r[1].score, reverse=True)
    if n_blocked:
        print(f":: {n_blocked} job(s) skipped by blocklist")
    summary = (f"scanned {len(jobs)}, {len(results)} match"
               f"{'' if len(results) == 1 else 'es'} "
               f"(ATS >= {a.threshold}% or title + >= {matcher.GOOD_MIN}%; "
               f"LinkedIn >= {a.linkedin_threshold}% + title)")
    print(f":: {summary}")

    cards = [telegram.format_job(job, m) for job, m in results]
    header = (f"\U0001F4E2 <b>Job matches</b> — {len(results)} new opening"
              f"{'s' if len(results) != 1 else ''}")

    if a.dry_run:
        print("\n--- DRY RUN (not posted) ---\n")
        print(header)
        for c in cards:
            print("\n" + c)
        return 0

    if not results:
        print(":: nothing new to post; done")
        if _bool_env("NOTIFY_EMPTY", True):
            telegram.send([f"\U0001F50E <b>Job matcher ran</b> — {summary}. "
                           f"No new matches today."])
            print(":: heartbeat sent")
        return 0

    messages = telegram.build_messages(cards, header)
    telegram.send(messages)
    print(f":: posted {len(messages)} Telegram message(s)")

    # Record what we posted so tomorrow doesn't repeat it.
    for job, _ in results:
        state_mod.mark_seen(seen, str(job.get("id") or job.get("source_url")))
    state_mod.save_seen(state_mod.prune(seen))
    print(":: state updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
