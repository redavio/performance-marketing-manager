#!/usr/bin/env bash
# Morning check with Claude Code, headless. Schedule it (cron, launchd or GitHub Actions):
#   0 6 * * 1-7  cd /path/to/performance-marketing-manager && ./run_daily.sh
# The first run asks you to sign in to the Redavio connectors.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p runs
claude -p "$(cat prompts/daily.md)" --mcp-config .mcp.json
