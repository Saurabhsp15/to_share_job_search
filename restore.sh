#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p "$HOME/.gemini/config/skills" \
         "$HOME/.gemini/antigravity/scratch/job-search/profile" \
         "$HOME/.gemini/antigravity/scratch/job-search/tracker" \
         "$HOME/.gemini/antigravity/scratch/job-search/digests" \
         "$HOME/.gemini/antigravity/scratch/job-search/drafts"

cp -R "$REPO_DIR/skill/"* "$HOME/.gemini/config/skills/"
cp -n "$REPO_DIR/workspace/profile/"* "$HOME/.gemini/antigravity/scratch/job-search/profile/" 2>/dev/null || true
cp -n "$REPO_DIR/workspace/tracker/"* "$HOME/.gemini/antigravity/scratch/job-search/tracker/" 2>/dev/null || true

chmod +x "$HOME/.gemini/config/skills/direct-portal-jobs/scripts/check_portals.py"

echo "Installed all 5 universal job-search skills into ~/.gemini/config/skills/"
echo "  - job-search-setup"
echo "  - linkedin-job-apply"
echo "  - linkedin-job-apply-post"
echo "  - naukri-job-apply"
echo "  - direct-portal-jobs"
echo ""
echo "Next step: Open Antigravity and run /job-search-setup to configure your resume, roles, plugins, and logins!"
