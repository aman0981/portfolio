"""Deterministic keyword matcher: score a job against each resume variant.

No embeddings, no LLM, no network. A job's text (title + tech_stack + required_skills +
jd_summary + jd_text) is normalised to a space-delimited lowercase blob, then each resume
variant's weighted keyword profile is checked against it.

match % for a variant = 100 * (0.75 * weighted-coverage(required) + 0.25 * weighted-coverage(preferred))

The best-scoring variant is the resume to send. `matched` lists the human-readable keyword
names found (for the Telegram card), so every reported match is explainable and factual.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from profiles import KEYWORDS, PROFILES, VARIANTS, W_REQUIRED, W_PREFERRED

_NON_TOKEN = re.compile(r"[^a-z0-9+#]+")


def normalize(text: str) -> str:
    """Lowercase, reduce every non-alphanumeric run (keeping + and #) to a single space,
    and pad with spaces so single-token forms match as whole words."""
    if not text:
        return " "
    return " " + _NON_TOKEN.sub(" ", text.lower()).strip() + " "


# Pre-normalise each surface form once, as a space-padded fragment for substring search.
_FORMS: dict[str, tuple[str, ...]] = {
    canon: tuple(" " + _NON_TOKEN.sub(" ", f.lower()).strip() + " " for f in forms)
    for canon, forms in KEYWORDS.items()
}


def _present(canon: str, blob: str) -> bool:
    return any(form in blob for form in _FORMS.get(canon, ()))


# Display bands (the posting decision itself lives in run.py, per-source).
STRONG_MIN = 55
GOOD_MIN = 35


def band_for(score: int) -> str:
    if score >= STRONG_MIN:
        return "Strong"
    if score >= GOOD_MIN:
        return "Good"
    return "Weak"


@dataclass
class JobMatch:
    variant: str                       # "A" | "B" | "C"
    score: int                         # best variant's match %, 0..100
    scores: dict[str, int]             # per-variant %
    matched: list[str] = field(default_factory=list)  # keyword names hit for the best variant
    title_signal: bool = False         # a role-title keyword (title:*) hit for the best variant
    band: str = "Weak"                 # Strong | Good | Weak


def _job_blob(job: dict) -> str:
    parts: list[str] = [
        job.get("title") or "",
        " ".join(job.get("tech_stack") or []),
        " ".join(job.get("required_skills") or []),
        job.get("jd_summary") or "",
        job.get("jd_text") or "",
    ]
    return normalize(" ".join(parts))


def _score_variant(blob: str, variant: str) -> tuple[int, list[str], bool]:
    prof = PROFILES[variant]
    req, pref = prof["required"], prof["preferred"]

    req_total = W_REQUIRED * len(req)
    pref_total = W_PREFERRED * len(pref)

    matched: list[str] = []
    title_hit = False
    req_hit = 0.0
    for canon in req:
        if _present(canon, blob):
            req_hit += W_REQUIRED
            if canon.startswith("title:"):
                title_hit = True
            else:
                matched.append(canon)
    pref_hit = 0.0
    for canon in pref:
        if _present(canon, blob):
            pref_hit += W_PREFERRED
            if canon.startswith("title:"):
                title_hit = True
            else:
                matched.append(canon)

    req_cov = (req_hit / req_total) if req_total else 0.0
    pref_cov = (pref_hit / pref_total) if pref_total else 0.0
    pct = round(100 * (0.75 * req_cov + 0.25 * pref_cov))
    return pct, matched, title_hit


def match_job(job: dict) -> JobMatch:
    """Score one job row (from fetch.py) against all three resume variants."""
    blob = _job_blob(job)
    scores: dict[str, int] = {}
    matched_by: dict[str, list[str]] = {}
    title_by: dict[str, bool] = {}
    for v in VARIANTS:
        pct, matched, title_hit = _score_variant(blob, v)
        scores[v] = pct
        matched_by[v] = matched
        title_by[v] = title_hit

    # Best variant = highest %. Deterministic tie-break by the VARIANTS order (A, B, C).
    best = max(VARIANTS, key=lambda v: (scores[v], -VARIANTS.index(v)))
    # De-duplicate matched keywords while preserving order.
    seen: set[str] = set()
    uniq = [m for m in matched_by[best] if not (m in seen or seen.add(m))]
    return JobMatch(variant=best, score=scores[best], scores=scores, matched=uniq,
                    title_signal=title_by[best], band=band_for(scores[best]))


# ---------------------------------------------------------------------------
# Light geography gate — keep India / remote / unspecified, drop clearly-foreign onsite.
# Permissive by design (snippets are thin): an unknown city is allowed, not vetoed.
# ---------------------------------------------------------------------------
_INDIA = (
    "india", "bengaluru", "bangalore", "hyderabad", "pune", "mumbai", "delhi", "gurgaon",
    "gurugram", "noida", "chennai", "kolkata", "ahmedabad", "indore", "jaipur", "ncr",
    "kochi", "coimbatore", "trivandrum", "thiruvananthapuram", "mohali", "chandigarh",
)
_FOREIGN = (
    "united states", "usa", "u.s.", "new york", "san francisco", "bay area", "california",
    "texas", "washington", "boston", "seattle", "austin", "chicago", "atlanta", "denver",
    "palo alto", "mountain view", "san jose", "sunnyvale", "cupertino", "menlo park",
    "redmond", "los angeles", "san diego", "irvine", "remote - us", "remote, us", "remote (us",
    "london", "united kingdom", "manchester", "germany", "berlin", "munich", "paris",
    "france", "canada", "toronto", "vancouver", "singapore", "australia", "sydney",
    "melbourne", "dublin", "ireland", "amsterdam", "netherlands", "spain", "madrid",
    "barcelona", "poland", "warsaw", "brazil", "mexico", "japan", "tokyo", "dubai", "uae",
    "tel aviv", "israel", "zurich", "switzerland", "stockholm", "sweden",
)


def location_ok(job: dict) -> bool:
    """True if the role is plausibly applicable from India.

    Order matters: an explicit India signal always passes; an explicit foreign signal fails
    even when the role is tagged remote ("Remote - US" is US-only remote, not India-eligible);
    everything else — generic "Remote", an unknown city, or no location at all — passes, and the
    human reviews the shortlist. (Checking foreign BEFORE remote is deliberate: a plain
    `is_remote`/"remote" short-circuit would let every US-remote role through.)
    """
    loc = (job.get("location") or "").lower()
    if any(t in loc for t in _INDIA):
        return True
    if any(t in loc for t in _FOREIGN):
        return False
    return True
