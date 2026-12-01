#!/usr/bin/env bash
# Regenerate every output from src/family-research.md and check it is safe to publish.
# Pushing is done by the agent through the GitHub connector (push_files to
# bayshores-cpu/robinson-family-research, branch main) - see
# /home/box/agent-data/shared/richard/family-research-site.md. Pushing
# src/family-research.md alone is enough: the Actions workflow rebuilds the
# HTML, Markdown and PDF and commits them, so they cannot drift apart.
set -euo pipefail
cd "$(dirname "$0")"
export TZ=Europe/London
python3 build.py site
python3 check_privacy.py site
# Files to push as text through the connector (PDF is binary; Actions builds it):
echo "Ready to push: src/family-research.md (required), plus optional text outputs:"
ls site/index.html site/family-research.md site/robots.txt site/llms.txt site/sitemap.xml
