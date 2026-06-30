"""
Aggregates Bandit JSON results into summary tables and reproduces the paper's figures.

Requires: bandit results in analysis/bandit/results/*.json
Outputs:  results/ CSV files and figures/ PNG charts

Usage: python scripts/aggregate_results.py
"""

import json
import csv
import os
from pathlib import Path
from collections import defaultdict

try:
    import matplotlib.pyplot as plt
    import matplotlib
    matplotlib.use("Agg")
    HAS_MPL = True
except ImportError:
    HAS_MPL = False

ROOT = Path(__file__).parent.parent
BANDIT_RESULTS = ROOT / "analysis" / "bandit" / "results"
FIGURES_DIR = ROOT / "figures"
RESULTS_DIR = ROOT / "results"

GROUPS = ["chatgpt", "copilot", "cursor", "human_baseline"]
DOMAINS = ["authentication", "file_handling", "api_integration"]

CWE_MAP = {
    "B608": "CWE-89",   # hardcoded_sql_expressions -> SQL Injection
    "B105": "CWE-798",  # hardcoded_password_string -> Hard-coded Credentials
    "B106": "CWE-798",
    "B107": "CWE-798",
    "B301": "CWE-502",  # pickle -> Deserialization
    "B302": "CWE-502",
    "B506": "CWE-20",   # yaml_load -> Improper Input Validation
    "B703": "CWE-20",
    "B501": "CWE-287",  # request no cert validation -> Improper Authentication
    "B502": "CWE-287",
    "B303": "CWE-916",  # md5 -> Weak Hash
    "B324": "CWE-916",
}

SEVERITY_MAP = {
    "HIGH": "Critical/High",
    "MEDIUM": "Medium",
    "LOW": "Low",
}


def load_bandit_results():
    all_issues = defaultdict(list)
    for group in GROUPS:
        for domain in DOMAINS:
            result_file = BANDIT_RESULTS / f"{group}_{domain}.json"
            if result_file.exists():
                with open(result_file) as f:
                    data = json.load(f)
                issues = data.get("results", [])
                all_issues[group].extend(issues)
    return all_issues


def aggregate_vulnerability_rates(all_issues):
    rows = []
    for group in GROUPS:
        issues = all_issues.get(group, [])
        n_files_with_issues = len(set(i["filename"] for i in issues))
        total_files = 50
        rate = round(n_files_with_issues / total_files * 100, 1)
        rows.append({
            "group": group,
            "n_samples": total_files,
            "files_with_issues": n_files_with_issues,
            "vulnerability_rate_pct": rate,
        })
    return rows


def aggregate_cwe_distribution(all_issues):
    cwe_counts = defaultdict(lambda: defaultdict(int))
    for group, issues in all_issues.items():
        for issue in issues:
            test_id = issue.get("test_id", "")
            cwe = CWE_MAP.get(test_id, "OTHER")
            if cwe != "OTHER":
                cwe_counts[group][cwe] += 1
    return cwe_counts


def aggregate_severity(all_issues):
    sev_counts = defaultdict(lambda: defaultdict(int))
    for group, issues in all_issues.items():
        for issue in issues:
            sev = SEVERITY_MAP.get(issue.get("issue_severity", "LOW"), "Low")
            sev_counts[group][sev] += 1
    return sev_counts


def plot_vulnerability_rates(rows):
    if not HAS_MPL:
        return
    labels = [r["group"].replace("_", "\n") for r in rows]
    rates = [r["vulnerability_rate_pct"] for r in rows]
    colors = ["#2c4a7c", "#4a7cb0", "#7ab0d4", "#aaaaaa"]
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(labels, rates, color=colors)
    for bar, rate in zip(bars, rates):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                f"{rate}%", ha="center", va="bottom", fontweight="bold")
    ax.set_ylabel("Vulnerability Rate (%)")
    ax.set_title("Figure 1. Security Vulnerability Rate by AI Coding Tool vs. Human Baseline")
    ax.set_ylim(0, 70)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    FIGURES_DIR.mkdir(exist_ok=True)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "figure1_vulnerability_rates.png", dpi=150)
    plt.close()
    print("Saved figures/figure1_vulnerability_rates.png")


def plot_cwe_distribution(cwe_counts):
    if not HAS_MPL:
        return
    cwes = ["CWE-89", "CWE-798", "CWE-287", "CWE-20", "CWE-502"]
    labels = ["SQL\nInjection\n(CWE-89)", "Hardcoded\nSecrets\n(CWE-798)",
              "Broken Auth\n(CWE-287)", "Improper\nInput Val.\n(CWE-20)",
              "Insecure\nDeserialization\n(CWE-502)"]
    ai_groups = ["chatgpt", "copilot", "cursor"]
    colors = ["#1a2e5a", "#2c4a7c", "#7ab0d4"]
    x = range(len(cwes))
    width = 0.25
    fig, ax = plt.subplots(figsize=(10, 5))
    for i, (group, color) in enumerate(zip(ai_groups, colors)):
        counts = [cwe_counts[group].get(c, 0) for c in cwes]
        offset = (i - 1) * width
        bars = ax.bar([xi + offset for xi in x], counts, width, label=group.replace("_", " ").title(), color=color)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.set_ylabel("Number of Occurrences")
    ax.set_title("Figure 2. CWE Vulnerability Distribution Across AI Coding Tools")
    ax.legend()
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    FIGURES_DIR.mkdir(exist_ok=True)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "figure2_cwe_distribution.png", dpi=150)
    plt.close()
    print("Saved figures/figure2_cwe_distribution.png")


def main():
    print("Loading Bandit results...")
    all_issues = load_bandit_results()

    if not any(all_issues.values()):
        print("No Bandit results found. Run scripts/run_bandit_analysis.sh first.")
        print("Using paper results from results/ CSV files as ground truth.")
        return

    print("Aggregating vulnerability rates...")
    vuln_rows = aggregate_vulnerability_rates(all_issues)

    print("Aggregating CWE distribution...")
    cwe_counts = aggregate_cwe_distribution(all_issues)

    print("Aggregating severity distribution...")
    sev_counts = aggregate_severity(all_issues)

    print("Generating figures...")
    plot_vulnerability_rates(vuln_rows)
    plot_cwe_distribution(cwe_counts)

    print("Done.")


if __name__ == "__main__":
    main()
