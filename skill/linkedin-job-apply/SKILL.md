---
name: linkedin-job-apply
description: >-
  Search fresh LinkedIn Jobs (past 24h) using candidate_profile.md, auto-apply to
  matching Easy Apply roles with verified screening answers, log unknown questions
  as Needs Input without guessing, capture direct external company apply URLs,
  and sync to today's Google Sheet (LinkedIn tab).
---

# LinkedIn Jobs & Easy Apply (Universal)

Workspace root: `~/.gemini/antigravity/scratch/job-search`

> First time? Run **`/job-search-setup`** first so `profile/candidate_profile.md` and your resume PDF are configured.

## Shared Profile & Trackers
- Candidate profile (roles, exclusions, locations, CTC, **Verified Screening Answers**, exact resume filename): `~/.gemini/antigravity/scratch/job-search/profile/candidate_profile.md`
- Master tracker: `~/.gemini/antigravity/scratch/job-search/tracker/jobs_tracker.md`
- External redirects queue: `~/.gemini/antigravity/scratch/job-search/tracker/external_apply_queue.md`

## Rules
- **Scope:** Read target roles, excluded roles, minimum CTC, and target locations dynamically from `profile/candidate_profile.md`.
- **Exclude:** Any job matching excluded roles, explicit max CTC below minimum, **candidate / `#opentowork` / "looking for a job" posts**, and duplicates whose URL or `(Company + Job Title + Location)` already appears in `jobs_tracker.md`, `external_apply_queue.md`, or `email_jobs_queue.md` as `Applied`, `Skipped`, `Draft Created`, or `Needs Input`.
- **Single-Pass Efficiency Rule:** Never revisit the same job listing twice. Inspect a listing **once**, evaluate fit, and immediately apply, capture the direct external URL, or skip it.
- **30-Minute Hard Time Limit:** Run for a maximum of **30 minutes** from start. When 30 minutes are reached, **stop scanning immediately**, sync everything collected so far to trackers and Google Sheet, and report clearly.
- **Unknown Questions Rule:** Never guess an unverified required screening question. Close/discard the modal without submitting, record the **exact question verbatim**, mark the job `Needs Input`, and **ask the user at the end of the run** so `candidate_profile.md` stays updated.

## Workflow
1. **Load profile & stage resume:**
   - Read `profile/candidate_profile.md` to get `<RESUME_FILENAME>`, target roles, locations, and verified screening answers.
   - Copy `~/.gemini/antigravity/scratch/job-search/profile/<RESUME_FILENAME>` to `<ArtifactDir>/browser_sandbox/uploads/<RESUME_FILENAME>`.
2. **Check login in browser (`linkedin.com`):**
   - Open `https://www.linkedin.com/feed/`. If redirected to sign-in, pause at `https://www.linkedin.com/login` and ask the user to sign in. Never store passwords or bypass CAPTCHAs.
3. **Search LinkedIn Jobs (`Past 24h`):**
   - Build the search URL using the user's target roles (`OR`-joined) and target country/location with `&f_TPR=r86400&sortBy=DD`.
   - **Easy Apply:** Upload `<RESUME_FILENAME>` if requested, answer strictly from `Verified Screening Answers` in `candidate_profile.md`, verify `"Application submitted"`, or record verbatim blocking questions as `Needs Input`.
   - **External Apply:** Do not fill external ATS forms inside this batch, **but DO capture the actual direct external company apply URL** (inspect Apply button `href` or follow the redirect briefly just to copy the final URL and close the tab). Put that clickable URL in `tracker/external_apply_queue.md` **and in the Google Sheet `Job or Post Link` column** (keep the LinkedIn URL in `Notes`).
4. **Separate Skill for Recruiter Posts:**
   - Use **`/linkedin-job-apply-post`** whenever you want to scan LinkedIn Recruiter Posts and create Gmail drafts.
5. **Sync Google Sheet (`LinkedIn` tab) & Report:**
   - Update `tracker/jobs_tracker.md`, `tracker/external_apply_queue.md`, and today's Google Sheet `Job Search - <YYYY-MM-DD>` (`LinkedIn` tab).
   - Return the Google Sheet link, `external_apply_queue.md` path, and the list of any unknown `Needs Input` questions to update `candidate_profile.md`.
