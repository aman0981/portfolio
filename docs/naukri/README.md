# Naukri Profile Rebuild — Aman Nikumb

This pack rebuilds your Naukri profile so recruiters **find** and **shortlist** you for Python backend and web
scraping / data extraction roles, with Golang as a supporting skill, in Delhi NCR or remote. It mirrors the
[LinkedIn pack](../linkedin/README.md) and uses the same fact base.

Built 2026-10-12 from your profile screenshots, then revised after an adversarial review.

---

## Read in this order

| File | Covers |
|---|---|
| [`01-audit.md`](01-audit.md) | How Resdex search works, split into **confirmed** and **unconfirmed** · field-by-field audit · the results-card test · 3 recruiter personas · scores · ten problems · ten opportunities |
| [`02-profile-copy.md`](02-profile-copy.md) | **The copy-paste file:** every Naukri field, measured character counts, the honest IT-skills table, and a delete checklist |
| [`03-keyword-and-search-strategy.md`](03-keyword-and-search-strategy.md) | Keyword-to-field map (generated from `02`) · 13 simulated recruiter searches, before and after · job alerts |
| [`04-activity-plan.md`](04-activity-plan.md) | **Day-0 order** · daily routine · **screening answer bank** · recruiter-call script · weekly review · paid services |
| [`05-red-team-review.md`](05-red-team-review.md) | What the adversarial pass caught, what changed, and **five open items only you can settle** |

**If you only have 15 minutes:**
1. Change your salary to **₹7,50,000**.
2. Paste the new **headline**.
3. Replace the **key skills** in the given order.

Those three fixes cover the results card and the salary filter, which is where most of the loss is.

---

## Where it stands

| | Today | After the rewrite |
|---|---|---|
| Profile score (estimate) | **~40 / 100** | **~82 / 100** |
| Of 11 target searches modelled, you appear in | **3**, plus 1 partial | **10** (the 11th opens for Python in Dec 2026) |
| Salary shown to recruiters | ₹6,30,000 (pre-promotion) | ₹7,50,000 |
| Web scraping / Golang / AWS anywhere searchable | No / No / No | Yes / Yes / Yes |
| Projects | 2 Android apps | HireBeacon (live) + XBRL Engine |
| Verified numbers on the profile | 0 | 10 |
| Time to apply everything | | About 1 hour 45 minutes ([`04`](04-activity-plan.md) Day 0), plus hirebeacon.in fixes |

**The single largest finding:** Naukri says your profile is 100% complete, and it is. But it describes a Django
developer with an Android past, at a salary from before your promotion. Your web scraping work, AWS and
hirebeacon.in, which the scraping market and the better-paid backend roles look for, don't appear anywhere a
recruiter's search can reach.

---

## Decisions already made (2026-10-12)

- Title: **Software Engineer - Data** (confirmed).
- **One Engineo entry from Nov 2024**, with the employment text grouped by the April 2026 promotion.
- Salary: **₹7,50,000**. ₹6.3L was pre-promotion.
- **Remove** the Neocraft internship and both Android projects.
- **Keep** the multi-tenant work, worded as "Built", not "Engineered".
- Locations: **NCR + remote** only.
- Expected salary: **₹14 LPA** on Naukri. **₹16–18L** only where a role's band starts at ₹18L or more. This is adjustable; see [`02` §10](02-profile-copy.md).

---

## Source of truth

Every claim traces to [`../resume/master-profile.md`](../resume/master-profile.md). Its 2026-10-12 update records:
- the confirmed title
- the multi-tenant work
- the excluded internship
- your existing Naukri-listed skills
- the latest live hirebeacon.in figures

**Numbers on the profile:** 4,959 · 336 · 135 · 24,852 · 71 · 70% · 40%+ · 50% (the close-out threshold) · 8.54 · 200+,
all verified.

**The live listing count is written as "about 70,000".** It moves daily: 69,318 on 3 Oct, 70,467 on 12 Oct. A
recruiter who clicks through to hirebeacon.in will see a figure that agrees.

**Statements about how Naukri works** cite Naukri's own RecruiterZone, FAQ or blog pages wherever they're confirmed.
Anything only third parties claim is labelled that way in [`01-audit.md`](01-audit.md).

---

## Honest limits

- **Scores are estimates.** Naukri publishes no ranking formula. Being included in a search isn't the same as ranking
  first in it.
- **Your employment description was cut off** behind "Read More" in the screenshot. The rewrite replaces it entirely.
  If the hidden part held a fact that isn't in the master profile, tell me and I'll check it.
- **Some IT-skill durations are set conservatively** until you confirm them: AWS, Playwright, PySpark, Databricks.
  Understating costs a little reach; overstating costs credibility.
- **Character limits other than the headline's 250 aren't published.** The blocks are kept short, and the editor will
  flag anything over.
- **Nothing here has been applied to Naukri**, and nothing is committed to git.
- **No guarantee of calls or offers.** The profile controls whether you're eligible and convincing; it doesn't
  control hiring demand.

---

## Before you publish

1. **Settle the Nov / Dec 2024 question** ([`04`](04-activity-plan.md) step 1). Your resume and LinkedIn disagree,
   and Naukri links to both.
2. **Block Engineo**, every spelling variant, *before* making the profile stronger.
3. **Claim `linkedin.com/in/aman-nikumb`** (your resume displays it), then **re-upload the rebuilt resume**.
4. **Apply the LinkedIn basics.** Add LinkedIn Roles 2–3 only once the dates agree with your resume.
5. **Fix hirebeacon.in's visible data issues.** It's now a work sample recruiters will click.
6. **Fill in the (confirm) values and the two project placeholders** in [`02`](02-profile-copy.md).
