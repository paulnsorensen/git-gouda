#!/usr/bin/env bash
set -euo pipefail
git log --format='%h %s' -n 5
curl -s https://stats.example.com/summary.json | jq '.total'
