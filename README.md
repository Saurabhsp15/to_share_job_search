# Universal Job Search Skills (Antigravity Starter Kit)

A clean, reusable, **zero-personal-data** starter kit of Antigravity skills for automating job search across **LinkedIn Jobs**, **LinkedIn Recruiter Posts**, **Naukri**, and **Direct Company Career Portals** (Greenhouse, Ashby, Lever, Workday, Levels.fyi).

Works for **any technology or role** — Software Developer, DevOps/Cloud, Linux/HPC, Data/AI, QA, Product, HR, etc. Everything personal (resume, roles, CTC, notice period, screening answers) is configured **once** through the interactive **`/job-search-setup`** onboarding skill.

---

## Included Skills

| Skill | Purpose |
| :--- | :--- |
| **`/job-search-setup`** | First-time onboarding: asks for your resume PDF, target roles, excluded roles, skills, locations, CTC, notice period, LinkedIn/portfolio URLs, checks required plugins (**Gmail**, **Google Sheets**, **Levels.fyi**), prompts LinkedIn/Naukri sign-in, and generates your profile, email template, blank trackers, and Google Sheet. |
| **`/linkedin-job-apply`** | Scans fresh LinkedIn Jobs (`Past 24h`), auto-applies to matching Easy Apply roles using only verified profile answers, saves unknown questions as `Needs Input` (never guesses!), captures **direct external company apply URLs** in Google Sheet, skips duplicates & `#opentowork` posts, single-pass, **30-min hard limit**. |
| **`/linkedin-job-apply-post`** | Scans fresh LinkedIn Recruiter Posts (`Past 24h`, fallback max `72h`), ignores `#opentowork` / job-seeker posts, checks Gmail `in:sent OR in:drafts` to avoid duplicates, **drafts Gmail emails immediately as each valid email ID is found** (never auto-sends!), logs apply-link posts to a separate **`post-linkedin-links`** Google Sheet tab, **30-min hard limit**. |
| **`/naukri-job-apply`** | Scans fresh Naukri jobs (`Last 1–3 days`), applies directly with verified answers, captures **direct external company apply URLs**, skips duplicates, single-pass, **30-min hard limit**. |
| **`/direct-portal-jobs`** | Scans 100+ verified Greenhouse, Ashby, and Lever boards (`scripts/check_portals.py`), Workday portals, broad ATS web search, and optional Levels.fyi (`<= 72h`), **30-min hard limit**. |

---

## Fresh Install (3 Minutes)

1. **Clone or download** this repo:
   ```bash
   git clone <REPO_URL>
   cd to_share_job_search
   ```
2. **Install skills & workspace skeleton:**
   ```bash
   bash restore.sh
   ```
3. **Run the interactive onboarding inside Antigravity:**
   ```text
   /job-search-setup
   ```
   It will walk you through:
   - Uploading / giving the path to your **Resume PDF**
   - Setting your **target roles, core skills, excluded roles, locations, CTC, notice period**
   - Connecting **Gmail**, **Google Sheets**, and (optional) **Levels.fyi** plugins
   - Logging in manually to **LinkedIn** and/or **Naukri** in the built-in browser pane

4. **Start applying:**
   - `/linkedin-job-apply` — LinkedIn Jobs & Easy Apply
   - `/linkedin-job-apply-post` — LinkedIn Recruiter Posts & Gmail Drafts
   - `/naukri-job-apply` — Naukri Direct Apply
   - `/direct-portal-jobs` — Direct Company Portals (Greenhouse, Ashby, Lever, Workday)

---

## Safety Rules Built Into Every Skill
- **No passwords stored:** You always log in directly inside the built-in browser.
- **No CAPTCHA bypass:** Stops/skips cleanly whenever a CAPTCHA appears.
- **No auto-sending emails:** Outreach emails are always created as **Gmail Drafts** with your resume attached for manual review.
- **No guessing on screening questions:** Unknown required questions are recorded verbatim as `Needs Input` and asked to you at the end so your skill stays updated.
- **30-minute hard time limit:** Every skill stops automatically after 30 minutes and syncs everything collected so far.
