---
name: naukri-job-apply
description: >-
  Search fresh jobs on Naukri (last 1-3 days) using candidate_profile.md, apply
  directly using verified screening answers, capture direct external company apply
  URLs, log skipped unknown questions as Needs Input, and sync to today's Google
  Sheet (Naukri tab).
---

# Naukri Job Search & Direct Apply (Universal)

Workspace root: `~/.gemini/antigravity/scratch/job-search`

> First time? Run **`/job-search-setup`** first so `profile/candidate_profile.md` and your resume PDF are configured.

## Shared Profile & Trackers
- Candidate profile (roles, exclusions, locations, CTC, **Verified Screening Answers**, exact `<RESUME_FILENAME>`): `~/.gemini/antigravity/scratch/job-search/profile/candidate_profile.md`
- Master tracker: `~/.gemini/antigravity/scratch/job-search/tracker/jobs_tracker.md`
- External redirects queue: `~/.gemini/antigravity/scratch/job-search/tracker/external_apply_queue.md`

## Rules
- **Freshness:** `Last 1 day` (`Today` / `Just now`), fallback `Last 3 days`.
- **Exclude:** Excluded roles from `candidate_profile.md`, explicit max CTC below minimum, **candidate-seeking posts**, and duplicates already in `jobs_tracker.md` / `external_apply_queue.md`.
- **Single-Pass Efficiency Rule:** Never revisit the same job listing twice. Inspect **once**, evaluate fit, and immediately apply, capture the direct external URL, or skip it.
- **30-Minute Hard Time Limit:** Run for a maximum of **30 minutes** from start. When 30 minutes are reached, **stop scanning immediately**, sync everything collected so far, and report clearly.

## Workflow
1. **Stage resume for upload:** Copy `~/.gemini/antigravity/scratch/job-search/profile/<RESUME_FILENAME>` to `<ArtifactDir>/browser_sandbox/uploads/<RESUME_FILENAME>`.
2. **Check login in browser (`naukri.com`):** Open `https://www.naukri.com/mnjuser/homepage`. If redirected to login, pause at `https://www.naukri.com/nlogin/login` and ask the user to log in. Never store passwords or bypass CAPTCHAs.
3. **Search & Recommended Jobs:** Search using the user's target roles, experience years, and `Last 1 day` / `Last 3 days` freshness, plus `https://www.naukri.com/mnjuser/recommendedjobs`.
4. **Apply & Screening Question Rule:**
   - **Direct Apply:** Answer strictly from `Verified Screening Answers` in `candidate_profile.md`. If an unverified required question or CAPTCHA appears, skip that job, record the **exact question verbatim**, mark `Needs Input`, and ask the user at the end so `candidate_profile.md` stays updated.
   - **External Company Site ("Apply on company site"):** Do not fill external forms during the batch, **but DO capture the actual direct external company apply URL** (inspect button `href` or open the redirect briefly just to copy the final URL, then close the tab). Put that clickable URL in `tracker/external_apply_queue.md` (`Source: Naukri`) **and in the Google Sheet `Naukri` tab link column** (keep the Naukri URL in `Notes`).
5. **Sync Trackers & Google Sheet (`Naukri` tab):** Update `jobs_tracker.md`, `external_apply_queue.md`, and today's Google Sheet `Job Search - <YYYY-MM-DD>` (`Naukri` tab). Always show the Google Sheet link and `external_apply_queue.md` path at the end.
