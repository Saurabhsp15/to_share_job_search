---
name: linkedin-job-apply-post
description: >-
  Search fresh LinkedIn Recruiter Posts (past 24h, fallback max 72h) using
  candidate_profile.md, ignore #opentowork/job-seeker posts, check Gmail
  sent/drafts for duplicates, immediately create Gmail drafts with the user's
  configured resume PDF as each valid email ID is found, save apply-link posts to
  the post-linkedin-links Google Sheet tab, and sync trackers.
---

# LinkedIn Recruiter Posts & Gmail Drafts (Universal)

Workspace root: `~/.gemini/antigravity/scratch/job-search`

> First time? Run **`/job-search-setup`** first so `profile/candidate_profile.md`, `profile/email_template.md`, and your resume PDF are configured.

## Shared Profile & Trackers
- Candidate profile (roles, exclusions, locations, exact `<RESUME_FILENAME>`): `~/.gemini/antigravity/scratch/job-search/profile/candidate_profile.md`
- Email template: `~/.gemini/antigravity/scratch/job-search/profile/email_template.md`
- External redirects queue: `~/.gemini/antigravity/scratch/job-search/tracker/external_apply_queue.md`
- Recruiter email posts & drafts queue: `~/.gemini/antigravity/scratch/job-search/tracker/email_jobs_queue.md`

## Rules
- **Freshness:** **Past 24 hours first** (`datePosted="past-24h"&sortBy="date_posted"`), fallback **max 72 hours** (`datePosted="past-week"&sortBy="date_posted"` keeping only posts aged `≤ 3d` / `≤ 72h`).
- **Exclude:** Excluded roles from `candidate_profile.md`, explicit max CTC below minimum, **candidate / `#opentowork` / "looking for a job" / "need a job" / "available for opportunities" posts**, and duplicates already logged in `email_jobs_queue.md`, `external_apply_queue.md`, or `jobs_tracker.md`.
- **Single-Pass Efficiency Rule:** Never revisit the same post twice. Expand (`...more`), evaluate fit, and extract **all** details in **one single pass** per post.
- **30-Minute Hard Time Limit:** Run for a maximum of **30 minutes** from start. When 30 minutes are reached, **stop scanning immediately**, sync everything collected so far, and report clearly.

## Workflow
1. **Check login in browser (`linkedin.com`):**
   - Open `https://www.linkedin.com/feed/`. If redirected to sign-in, pause at `https://www.linkedin.com/login` and ask the user to sign in. Never store passwords or bypass CAPTCHAs.
2. **Search LinkedIn Recruiter Posts (`24h` first, fallback max `72h`):**
   - LinkedIn content search works best with simple unnested queries built from the user's target roles (e.g., `"<ROLE_1>" hiring`, `"<ROLE_2>" hiring`).
   - Expand truncated posts (`...more`) to extract: Poster/Company, Role Title, Location, Experience, Post Age, Recruiter Email ID, Direct Apply Link (if any), and Post URL.
3. **Draft-As-You-Go (DO NOT wait until the end of the scan!):**
   - **As soon as** each valid matching post with a recruiter email ID is found:
     - **Strict Gmail & Tracker Duplicate Check (BEFORE creating any draft):**
       - Skip if email/URL or `(Company + Role + Location)` is already in `tracker/email_jobs_queue.md`.
       - Run live Gmail check:
         ```bash
         gmail readonly search "to:<recruiter_email> (in:sent OR in:drafts)" --max 5
         ```
       - If ANY email to `<recruiter_email>` is already **Drafted** or **Sent**, **SKIP** and log `Skipped (Already drafted/sent)` in `email_jobs_queue.md`.
     - If NEW, **create the Gmail draft immediately** with `<RESUME_FILENAME>` attached (never send automatically):
       - Format body using `profile/email_template.md`, save to `drafts/YYYY-MM-DD-<company>-<role>.md`.
       - Run:
         ```bash
         gmail mutate create-draft --to "<recruiter_email>" --subject "Application for <Role Title> — <FULL_NAME>" --md --body-file "<draft_path>" --file "$HOME/.gemini/antigravity/scratch/job-search/profile/<RESUME_FILENAME>"
         ```
     - Log it immediately in `tracker/email_jobs_queue.md`.
   - If a matching post has a **direct job apply link** (instead of an email), log it in `tracker/external_apply_queue.md` and the **`post-linkedin-links`** Google Sheet tab.
4. **Sync Google Sheet (`LinkedIn` & `post-linkedin-links` tabs) & Report:**
   - Update today's Google Sheet `Job Search - <YYYY-MM-DD>`:
     - **`LinkedIn` tab:** All Email Drafts (with Draft ID) and Skipped email posts (with reason).
     - **`post-linkedin-links` tab:** (Create via `gsheets mutate add-sheet` if missing) Columns: `Date | Company / Poster | Job Title | Location | Experience | Post Age | Direct Apply Link | Post URL | Status | Notes`.
   - Always show the Google Sheet link, `email_jobs_queue.md` path, and `external_apply_queue.md` path at the end.
