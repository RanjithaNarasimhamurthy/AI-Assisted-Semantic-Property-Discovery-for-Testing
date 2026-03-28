"""
run_tests.py
============
Part 2 — runs all generated Hypothesis tests and records outcomes.

Usage:
    python run_tests.py

Outputs:
    test_results.json    — structured pass/fail/error data
    test_results.md      — formatted report for submission
"""

import json
import subprocess
import sys
import logging
from pathlib import Path
from datetime import datetime
from collections import Counter
import re

TESTS_DIR      = Path("tests")
PROGRAMS_DIR   = Path("python_programs")
RESULTS_JSON   = Path("test_results.json")
RESULTS_REPORT = Path("test_results.md")
LOG_FILE       = Path("run_tests.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger(__name__)


def run_single_test(test_file: Path, programs_dir: Path) -> dict:
    result = {
        "file": test_file.name,
        "program": test_file.stem.replace("test_", ""),
        "status": "unknown",
        "passed": 0,
        "failed": 0,
        "errors": 0,
        "output": "",
        "failure_details": [],
    }

    try:
        proc = subprocess.run(
            [
                sys.executable, "-m", "pytest",
                str(test_file.resolve()),   # absolute path to test file
                "-v",
                "--tb=short",
                "--timeout=30",
                f"--import-mode=importlib", # resolve imports from cwd
            ],
            capture_output=True,
            text=True,
            timeout=120,
            cwd=str(programs_dir.resolve()), # run FROM python_programs so imports work
        )

        output = proc.stdout + proc.stderr
        result["output"] = output[:3000]

        # Parse pytest summary line
        for line in output.splitlines():
            line_lower = line.lower()
            if "passed" in line_lower or "failed" in line_lower or "error" in line_lower:
                p = re.search(r"(\d+) passed", line)
                f = re.search(r"(\d+) failed", line)
                e = re.search(r"(\d+) error",  line)
                if p: result["passed"] = int(p.group(1))
                if f: result["failed"] = int(f.group(1))
                if e: result["errors"] = int(e.group(1))

        # Collect failure details
        if proc.returncode != 0:
            failures = []
            current = []
            in_failure = False
            for line in output.splitlines():
                if line.startswith("FAILED") or line.startswith("ERROR"):
                    in_failure = True
                    current = [line]
                elif in_failure and line.startswith("_ "):
                    failures.append("\n".join(current))
                    current = [line]
                elif in_failure:
                    current.append(line)
            if current:
                failures.append("\n".join(current))
            result["failure_details"] = failures[:5]

        # Determine status
        if proc.returncode == 0:
            result["status"] = "all_passed"
        elif result["errors"] > 0 and result["passed"] == 0 and result["failed"] == 0:
            result["status"] = "collection_error"
        elif result["failed"] > 0 and result["passed"] > 0:
            result["status"] = "partial_pass"
        elif result["failed"] > 0:
            result["status"] = "all_failed"
        else:
            result["status"] = "error"

    except subprocess.TimeoutExpired:
        result["status"] = "timeout"
        result["output"] = "Test timed out after 120s"
    except Exception as e:
        result["status"] = "runner_error"
        result["output"] = str(e)

    return result


def build_markdown_report(all_results: list, stats: dict) -> str:
    lines = [
        "# Part 2 — Test Results Report",
        "",
        f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*",
        "",
        "## Summary",
        "",
        "| Metric | Count |",
        "|--------|-------|",
        f"| Total programs tested | {stats['total']} |",
        f"| All tests passed | {stats['all_passed']} |",
        f"| Partial pass (some failed) | {stats['partial_pass']} |",
        f"| All tests failed | {stats['all_failed']} |",
        f"| Collection/import errors | {stats['collection_error']} |",
        f"| Timeouts | {stats['timeout']} |",
        f"| Total individual tests passed | {stats['total_passed']} |",
        f"| Total individual tests failed | {stats['total_failed']} |",
        "",
        "---",
        "",
        "## Results by Program",
        "",
        "| Program | Status | Passed | Failed | Errors |",
        "|---------|--------|--------|--------|--------|",
    ]

    for r in all_results:
        lines.append(
            f"| `{r['program']}` | {r['status']} "
            f"| {r['passed']} | {r['failed']} | {r['errors']} |"
        )

    lines += ["", "---", "", "## Failure Details", ""]

    for r in all_results:
        if r["status"] == "all_passed":
            continue
        lines += [f"### `{r['program']}.py` — {r['status']}", ""]
        if r["failure_details"]:
            for detail in r["failure_details"]:
                lines += ["```", detail.strip(), "```", ""]
        elif r["output"]:
            lines += ["```", r["output"][:500], "```", ""]

    return "\n".join(lines)


def main():
    # Check pytest
    try:
        subprocess.run([sys.executable, "-m", "pytest", "--version"],
                       capture_output=True, check=True)
    except Exception:
        log.error("pytest not found. Run: pip install pytest pytest-timeout hypothesis")
        return

    # Check programs dir exists
    if not PROGRAMS_DIR.exists():
        log.error(f"{PROGRAMS_DIR}/ not found. Make sure you run this from cs206_project/")
        return

    # Collect test files
    test_files = sorted(TESTS_DIR.glob("test_*.py"))
    if not test_files:
        log.error(f"No test files found in {TESTS_DIR}/. Run generate_tests.py first.")
        return

    log.info(f"Found {len(test_files)} test files to run.")

    all_results = []
    try:
        from tqdm import tqdm
        iterator = tqdm(test_files, desc="Running tests")
    except ImportError:
        iterator = test_files

    for test_file in iterator:
        log.info(f"Running {test_file.name}...")
        result = run_single_test(test_file, PROGRAMS_DIR)
        all_results.append(result)
        log.info(
            f"  → {result['status']}: "
            f"{result['passed']} passed, {result['failed']} failed, {result['errors']} errors"
        )

    # Stats
    status_counts = Counter(r["status"] for r in all_results)
    stats = {
        "total":            len(all_results),
        "all_passed":       status_counts.get("all_passed", 0),
        "partial_pass":     status_counts.get("partial_pass", 0),
        "all_failed":       status_counts.get("all_failed", 0),
        "collection_error": status_counts.get("collection_error", 0),
        "timeout":          status_counts.get("timeout", 0),
        "total_passed":     sum(r["passed"] for r in all_results),
        "total_failed":     sum(r["failed"] for r in all_results),
    }

    # Save JSON
    RESULTS_JSON.write_text(json.dumps({"stats": stats, "results": all_results}, indent=2))
    log.info(f"Results saved to {RESULTS_JSON}")

    # Save Markdown
    report = build_markdown_report(all_results, stats)
    RESULTS_REPORT.write_text(report)
    log.info(f"Report saved to {RESULTS_REPORT}")

    # Print summary
    print("\n" + "=" * 55)
    print(f"  Total programs : {stats['total']}")
    print(f"  All passed     : {stats['all_passed']}")
    print(f"  Partial pass   : {stats['partial_pass']}")
    print(f"  All failed     : {stats['all_failed']}")
    print(f"  Import errors  : {stats['collection_error']}")
    print(f"  Individual PASS : {stats['total_passed']}")
    print(f"  Individual FAIL : {stats['total_failed']}")
    print("=" * 55)


if __name__ == "__main__":
    main()