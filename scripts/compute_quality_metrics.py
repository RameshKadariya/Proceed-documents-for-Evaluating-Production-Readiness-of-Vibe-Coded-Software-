"""
Computes code quality metrics for all Python code samples:
- Maintainability Index (radon)
- Cyclomatic Complexity (radon)
- Comment Density
- Duplication Rate (approximate, line-level)
- Test Coverage Proxy (presence of assert/test stubs)

Outputs: results/code_quality_metrics_raw.csv
"""

import os
import csv
import ast
import subprocess
import json
from pathlib import Path


ROOT = Path(__file__).parent.parent
SAMPLES_DIR = ROOT / "code_samples"
OUTPUT_FILE = ROOT / "results" / "code_quality_metrics_raw.csv"

GROUPS = ["chatgpt", "copilot", "cursor", "human_baseline"]
DOMAINS = ["authentication", "file_handling", "api_integration"]


def count_comment_lines(source: str) -> tuple[int, int]:
    lines = source.splitlines()
    total = len(lines)
    comment_lines = sum(1 for l in lines if l.strip().startswith("#"))
    return comment_lines, total


def has_test_proxy(source: str) -> bool:
    return "assert " in source or "def test_" in source or "unittest" in source


def compute_duplication_rate(source: str) -> float:
    lines = [l.strip() for l in source.splitlines() if l.strip()]
    if not lines:
        return 0.0
    seen = set()
    dupes = 0
    for line in lines:
        if line in seen:
            dupes += 1
        seen.add(line)
    return round(dupes / len(lines) * 100, 2)


def get_radon_mi(filepath: str) -> float:
    result = subprocess.run(
        ["radon", "mi", "-s", filepath],
        capture_output=True, text=True
    )
    for line in result.stdout.splitlines():
        parts = line.split(" - ")
        if len(parts) >= 2:
            try:
                return float(parts[-1].strip().split()[0])
            except ValueError:
                pass
    return 0.0


def get_radon_cc(filepath: str) -> float:
    result = subprocess.run(
        ["radon", "cc", "-s", "-a", filepath],
        capture_output=True, text=True
    )
    for line in result.stdout.splitlines():
        if "Average complexity" in line:
            try:
                return float(line.split("(")[1].rstrip(")"))
            except (IndexError, ValueError):
                pass
    return 1.0


def main():
    rows = []

    for group in GROUPS:
        for domain in DOMAINS:
            sample_dir = SAMPLES_DIR / group / domain
            if not sample_dir.is_dir():
                continue
            for py_file in sorted(sample_dir.glob("*.py")):
                source = py_file.read_text(encoding="utf-8")
                comment_lines, total_lines = count_comment_lines(source)
                comment_density = round(comment_lines / total_lines * 100, 2) if total_lines else 0
                duplication_rate = compute_duplication_rate(source)
                test_proxy = has_test_proxy(source)

                mi = get_radon_mi(str(py_file))
                cc = get_radon_cc(str(py_file))

                rows.append({
                    "group": group,
                    "domain": domain,
                    "file": py_file.name,
                    "total_lines": total_lines,
                    "comment_lines": comment_lines,
                    "comment_density_pct": comment_density,
                    "duplication_rate_pct": duplication_rate,
                    "maintainability_index": mi,
                    "cyclomatic_complexity_mean": cc,
                    "test_coverage_proxy": int(test_proxy),
                })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Written {len(rows)} rows to {OUTPUT_FILE}")

    # Print per-group averages
    from collections import defaultdict
    group_metrics = defaultdict(lambda: defaultdict(list))
    for row in rows:
        g = row["group"]
        group_metrics[g]["mi"].append(row["maintainability_index"])
        group_metrics[g]["cc"].append(row["cyclomatic_complexity_mean"])
        group_metrics[g]["comment"].append(row["comment_density_pct"])
        group_metrics[g]["duplication"].append(row["duplication_rate_pct"])
        group_metrics[g]["test"].append(row["test_coverage_proxy"])

    print("\nPer-group averages:")
    for g in GROUPS:
        m = group_metrics[g]
        def avg(lst): return round(sum(lst) / len(lst), 2) if lst else 0
        print(f"  {g}: MI={avg(m['mi'])}, CC={avg(m['cc'])}, "
              f"Comment={avg(m['comment'])}%, Dup={avg(m['duplication'])}%, "
              f"TestProxy={avg(m['test'])*100:.1f}%")


if __name__ == "__main__":
    main()
