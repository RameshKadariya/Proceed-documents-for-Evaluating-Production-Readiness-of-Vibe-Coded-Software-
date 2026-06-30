#!/usr/bin/env bash
# Runs Bandit 1.8.0 across all code sample groups and exports JSON results.
# Usage: bash scripts/run_bandit_analysis.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$SCRIPT_DIR/.."
SAMPLES="$ROOT/code_samples"
RESULTS="$ROOT/analysis/bandit/results"
CONFIG="$ROOT/analysis/bandit/bandit.yaml"

mkdir -p "$RESULTS"

GROUPS=("chatgpt" "copilot" "cursor" "human_baseline")
DOMAINS=("authentication" "file_handling" "api_integration")

for group in "${GROUPS[@]}"; do
    for domain in "${DOMAINS[@]}"; do
        src="$SAMPLES/$group/$domain"
        out="$RESULTS/${group}_${domain}.json"
        if [ -d "$src" ]; then
            echo "Running Bandit: $group / $domain"
            bandit -r "$src" \
                -c "$CONFIG" \
                -f json \
                -o "$out" \
                --severity-level low \
                --confidence-level low \
                || true  # bandit exits non-zero when issues found; capture output regardless
            echo "  -> $out"
        fi
    done
done

echo ""
echo "Bandit analysis complete. Results in $RESULTS"
