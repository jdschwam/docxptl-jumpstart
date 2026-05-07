#!/bin/zsh
set -euo pipefail
cat > output/sample-report.md <<'MD'
# Sample Report

## Executive Summary
This is a sample markdown export path for later Pandoc experiments.

## Highlights
- Strong access
- Good frontage
- Nearby growth
MD
print "Created output/sample-report.md"
