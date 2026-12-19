---
name: job-search-setup
description: >-
  Interactive first-time onboarding wizard for the Universal Job Search Skills.
  Asks the user for their resume PDF, target roles, tech stack, excluded roles,
  locations, experience, CTC, notice period, and URLs; checks Gmail/Google Sheets/Levels.fyi
  plugin sign-ins; prompts LinkedIn/Naukri login; and generates candidate_profile.md,
  email_template.md, blank trackers, and today's Google Sheet.
---

# Universal Job Search — First-Time Setup Wizard (`/job-search-setup`)

Workspace root: `~/.gemini/antigravity/scratch/job-search`

Run this **once** before using `/linkedin-job-apply`, `/linkedin-job-apply-post`, `/naukri-job-apply`, or `/direct-portal-jobs` (or anytime you want to update your profile).

## Workflow

1. **Collect Candidate Info & Job Requirements (ask interactively if missing):**
   - **Resume PDF:** Ask the user for the path to their resume PDF (or ask them to attach/upload it). Copy it to `~/.gemini/antigravity/scratch/job-search/profile/<Resume_Filename>.pdf` and record the exact filename.
   - **Identity & Contact:** Full Name, Email, Phone, LinkedIn profile URL, Portfolio/GitHub URL (optional).
   - **Target Roles & Tech Stack:** Exact target job titles (3–6 titles), core skills & tools, and **excluded roles** (e.g., titles to skip).
   - **Locations & Compensation:** Current city, preferred/relocation cities (or Remote), minimum acceptable CTC, Current CTC, Expected CTC, Official Notice Period, Total Experience (years + additional months).
   - **Common Screening Answers:** Immediate/urgent start (`Yes`/`No`), Last Working Day rule while currently employed, willingness for in-person interviews in target cities, and key skill-specific years of experience.

2. **Generate Profile, Email Template & Blank Trackers:**
   - Using `workspace/profile/candidate_profile.template.md`, write `~/.gemini/antigravity/scratch/job-search/profile/candidate_profile.md`.
   - Using `workspace/profile/email_template.template.md`, write `~/.gemini/antigravity/scratch/job-search/profile/email_template.md`.
   - Ensure blank tracker headers exist at `~/.gemini/antigravity/scratch/job-search/tracker/`:
     - `jobs_tracker.md`
     - `external_apply_queue.md`
     - `email_jobs_queue.md`
     - `direct_company_portals.md`

3. **Check Plugin Connections & Accounts:**
   - Call `list_plugin_accounts` to verify:
     - **Gmail** (`gmail` CLI) — needed for creating recruiter email drafts (never auto-sent)
     - **Google Sheets** (`gsheets` CLI) — needed for syncing daily results into `Job Search - YYYY-MM-DD`
     - **Levels.fyi** (optional) — useful for `/direct-portal-jobs`
   - If any required plugin is **not connected**, search the Marketplace or clearly tell the user which plugin to connect/sign in to in the Plugins Manager, and wait until they confirm.

4. **Create Today's Google Sheet (`Job Search - <YYYY-MM-DD>`):**
   - Check if `Job Search - <YYYY-MM-DD>` already exists via `gsheets readonly list`.
   - If not, create it with tabs: `Summary`, `LinkedIn`, `post-linkedin-links`, `Naukri`, and `Direct Apply`, and add clean header rows.

5. **Check Browser Logins (Manual Sign-in — Never Store Passwords):**
   - Ask the user which sites they plan to use (**LinkedIn**, **Naukri**).
   - Offer to open `https://www.linkedin.com/login` and/or `https://www.naukri.com/nlogin/login` in the built-in browser so the user can sign in once (+ 2FA/CAPTCHA manually).

6. **Finish & Next Steps:**
   - Display a concise summary of the saved profile path, resume filename, connected plugins, and Google Sheet link.
   - Remind the user they can now run `/linkedin-job-apply`, `/linkedin-job-apply-post`, `/naukri-job-apply`, or `/direct-portal-jobs`.
