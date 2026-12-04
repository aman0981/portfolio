"""Persisted 'already posted' state so the daily run never re-posts a job.

State is a JSON file committed back to the repo by the GitHub Action:
  { "seen": { "<job_id>": "<iso-date-first-posted>", ... } }

Entries older than RETENTION_DAYS are pruned so the file stays small and a job that
re-appears months later can be surfaced again.
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

STATE_PATH = Path(__file__).resolve().parent / "state" / "seen_jobs.json"
RETENTION_DAYS = 60


def load_seen() -> dict[str, str]:
    try:
        data = json.loads(STATE_PATH.read_text(encoding="utf-8"))
        seen = data.get("seen", {})
        return seen if isinstance(seen, dict) else {}
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def is_seen(seen: dict[str, str], job_id: str) -> bool:
    return job_id in seen


def mark_seen(seen: dict[str, str], job_id: str) -> None:
    seen[job_id] = dt.date.today().isoformat()


def prune(seen: dict[str, str]) -> dict[str, str]:
    cutoff = dt.date.today() - dt.timedelta(days=RETENTION_DAYS)
    kept: dict[str, str] = {}
    for jid, date_str in seen.items():
        try:
            seen_on = dt.date.fromisoformat(date_str)
        except (ValueError, TypeError):
            continue  # drop malformed entries
        if seen_on >= cutoff:
            kept[jid] = date_str
    return kept


def save_seen(seen: dict[str, str]) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {"updated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
               "seen": seen}
    STATE_PATH.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
