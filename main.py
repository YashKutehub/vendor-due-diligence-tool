"""
Vendor Due Diligence Tool - main entry point.

Usage
-----
    python main.py --demo          # run with built-in demo data
    python main.py                 # same as --demo (default)
"""

import argparse
import os
import sys
import time

# Force UTF-8 output on Windows to handle progress bar characters
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Make sure src/ is importable
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from config import DEMO_COMPANIES, OUTPUT_DIR, REPORT_FILENAME, LOG_FILENAME
from src.mca_lookup import lookup_company
from src.web_researcher import research_company
from src.risk_classifier import classify
from src.report_builder import build_report, save_csv_log


# --- Simple terminal progress bar -----------------------------------------

def _progress_bar(current: int, total: int, width: int = 40) -> str:
    filled = int(width * current / total)
    bar = "#" * filled + "-" * (width - filled)
    pct = int(100 * current / total)
    return f"[{bar}] {pct:3d}%  ({current}/{total})"


# --- Classification colour codes for terminal -----------------------------

_TERM = {
    "Verified": "\033[92m",               # green
    "Review Required": "\033[93m",        # yellow
    "Insufficient Evidence": "\033[91m",  # red
    "reset": "\033[0m",
}


def _coloured(text: str, classification: str) -> str:
    c = _TERM.get(classification, "")
    return f"{c}{text}{_TERM['reset']}"


# --- Core pipeline ---------------------------------------------------------

def run_due_diligence(company_names: list[str]) -> list[dict]:
    results = []
    total = len(company_names)

    print()
    print("=" * 60)
    print("  VENDOR DUE DILIGENCE TOOL  -  Indian MCA Registry Check")
    print("=" * 60)
    print(f"  Evaluating {total} vendor(s)...")
    print()

    for i, name in enumerate(company_names, start=1):
        bar = _progress_bar(i - 1, total)
        print(f"  {bar}  Processing: {name[:35]:<35}", end="\r")
        time.sleep(0.05)

        mca_result = lookup_company(name)
        web_result = research_company(name)
        cls_result = classify(mca_result, web_result)

        results.append({
            "company_name": name,
            "mca_result": mca_result,
            "web_result": web_result,
            "classification_result": cls_result,
        })

    print(f"  {_progress_bar(total, total)}  Complete!              ")
    return results


def print_summary(results: list[dict]) -> None:
    print()
    print("-" * 60)
    print("  RESULTS SUMMARY")
    print("-" * 60)
    fmt = "  {:<42} {:>5}  {}"
    print(fmt.format("Company", "Score", "Classification"))
    print("  " + "-" * 58)
    for r in results:
        cls = r["classification_result"]
        label = _coloured(cls["classification"], cls["classification"])
        print(fmt.format(r["company_name"][:42], cls["score"], label))

    counts = {}
    for r in results:
        c = r["classification_result"]["classification"]
        counts[c] = counts.get(c, 0) + 1

    print()
    print("  Totals:")
    for k, v in counts.items():
        print(f"    {_coloured(k, k)}: {v}")


# --- Entry point -----------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Vendor Due Diligence Tool - verifies Indian companies via MCA data."
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        default=True,
        help="Run with built-in demo company list (default).",
    )
    args = parser.parse_args()

    companies = DEMO_COMPANIES

    results = run_due_diligence(companies)
    print_summary(results)

    print()
    print("-" * 60)
    excel_path = build_report(results, OUTPUT_DIR, REPORT_FILENAME)
    csv_path = save_csv_log(results, OUTPUT_DIR, LOG_FILENAME)

    print(f"  Excel report : {excel_path}")
    print(f"  CSV log      : {csv_path}")
    print("-" * 60)
    print("  Done. Open the Excel file to view the full report.")
    print()


if __name__ == "__main__":
    main()
