#!/usr/bin/env bash
# Runs SonarQube scanner against the code samples.
# Requires: Docker, sonar-scanner CLI on PATH, and a running SonarQube instance.
# Usage: bash scripts/run_sonarqube_analysis.sh

set -euo pipefail

SONAR_HOST="${SONAR_HOST:-http://localhost:9000}"
SONAR_TOKEN="${SONAR_TOKEN:?Set SONAR_TOKEN environment variable}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$SCRIPT_DIR/.."

echo "Starting SonarQube (Docker)..."
docker run -d \
    --name sonarqube-vibecoding \
    -p 9000:9000 \
    sonarqube:community \
    2>/dev/null || echo "SonarQube container already running"

echo "Waiting for SonarQube to be ready..."
until curl -sf "$SONAR_HOST/api/system/status" | grep -q '"status":"UP"'; do
    sleep 5
done

GROUPS=("chatgpt" "copilot" "cursor" "human_baseline")
DOMAINS=("authentication" "file_handling" "api_integration")

for group in "${GROUPS[@]}"; do
    for domain in "${DOMAINS[@]}"; do
        src="$ROOT/code_samples/$group/$domain"
        if [ -d "$src" ]; then
            echo "Scanning: $group / $domain"
            sonar-scanner \
                -Dsonar.projectKey="vibecoding-${group}-${domain}" \
                -Dsonar.sources="$src" \
                -Dsonar.host.url="$SONAR_HOST" \
                -Dsonar.login="$SONAR_TOKEN" \
                -Dsonar.python.version=3.11 \
                -Dsonar.sourceEncoding=UTF-8
        fi
    done
done

echo "SonarQube analysis complete."
