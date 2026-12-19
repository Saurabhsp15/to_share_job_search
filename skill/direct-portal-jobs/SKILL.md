---
name: direct-portal-jobs
description: >-
  Scan direct company career portals (Greenhouse, Ashby, Lever, Workday, and
  optional Levels.fyi direct ATS) without LinkedIn or Naukri, filter fresh 24-72h
  jobs using candidate_profile.md, save to direct_company_portals.md, and update
  today's Google Sheet (Direct Apply tab).
---

# Direct Company Portals Job Scanner (Universal)

Workspace root: `~/.gemini/antigravity/scratch/job-search`

> First time? Run **`/job-search-setup`** first so `profile/candidate_profile.md` and your resume PDF are configured.

## Shared Profile & Trackers
- Candidate profile: `~/.gemini/antigravity/scratch/job-search/profile/candidate_profile.md`
- Portal boards config: `~/.gemini/antigravity/scratch/job-search/profile/company_portals.json`
- Scanner script: `~/.gemini/config/skills/direct-portal-jobs/scripts/check_portals.py`
- Direct portals queue: `~/.gemini/antigravity/scratch/job-search/tracker/direct_company_portals.md`
- Master deduplication tracker: `~/.gemini/antigravity/scratch/job-search/tracker/jobs_tracker.md`
- Daily digests: `~/.gemini/antigravity/scratch/job-search/digests/YYYY-MM-DD.md`

## Rules
- **Scope:** Read target roles, excluded roles, minimum CTC, and locations dynamically from `profile/candidate_profile.md`.
- **Freshness:** Prioritize `<= 24h`, then `<= 72h`. Skip older postings and duplicates already in `jobs_tracker.md` or `direct_company_portals.md`.
- **30-Minute Hard Time Limit:** Run for a maximum of **30 minutes** from start. When 30 minutes are reached, **stop scanning immediately**, sync everything collected so far, and report clearly.

## Workflow
1. **Load context:** Read `profile/candidate_profile.md`, `tracker/jobs_tracker.md`, and `tracker/direct_company_portals.md`.
2. **Run Direct ATS Scanner (Greenhouse, Ashby, Lever):**
   ```bash
   python3 "$HOME/.gemini/config/skills/direct-portal-jobs/scripts/check_portals.py" --hours 72
   ```
3. **Optional Levels.fyi Search (`<= 72h`):** If `levels-fyi_levels-fyi` MCP tools are connected, call `search-jobs` with `postedWithinDays: 3`, `sortBy: "date_published"`, querying keywords from the user's target roles.
4. **Broad Web Search Across ATS Domains:** Search `boards.greenhouse.io`, `job-boards.greenhouse.io`, `jobs.ashbyhq.com`, `jobs.lever.co`, `myworkdayjobs.com`, `smartrecruiters.com`, `icims.com`, and `successfactors.com` for fresh 24–72h postings matching the user's target roles & locations.
5. **Update Trackers, Daily Digest & Google Sheet (`Direct Apply` tab):**
   - Save new findings to `tracker/direct_company_portals.md`, `tracker/jobs_tracker.md`, and `digests/<YYYY-MM-DD>.md`.
   - Sync to today's Google Sheet `Job Search - <YYYY-MM-DD>` (`Direct Apply` tab + `Summary` counts).
   - If any High/Medium-fit posting has a direct recruiter email, check Gmail `in:sent OR in:drafts` first, then create a **Gmail draft** (never auto-send) with `profile/<RESUME_FILENAME>` attached.
   - Always include the Google Sheet link and `direct_company_portals.md` path in the summary.
