#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="491"
SKILL_SLUG="pro-youtube-creator-channel-system"
REPO_URL="https://github.com/vbc-official/pro-youtube-creator-channel-system.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Channel Niche & Viewer Avatar" "Core topic area, target audience skill level, and channel goal (ads, sponsorships, product funnel)."
  printf '  - %s: %s\n' "Publishing Cadence & Hours" "Realistic upload frequency (e.g., 1x/week or 2x/month) and weekly production hours."
  printf '  - %s: %s\n' "Current Bottlenecks & Metrics" "Biggest slowdowns (scripting, editing, thumbnails) and current CTR / Average View Duration if available."
  printf '  - %s: %s\n' "Gear & Team Setup" "Solo creator vs. outsourced editor/thumbnail designer."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Title & Thumbnail Packaging scorecard and pre-flight checklist."
  printf '%s\n' "2. [ ] High-retention video script template (Hook, Re-hooks, Payoff, CTA)."
  printf '%s\n' "3. [ ] End-to-end production pipeline stages and batching schedule."
  printf '%s\n' "4. [ ] Post-publish 48-hour diagnostic and monthly outlier review sheet."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
