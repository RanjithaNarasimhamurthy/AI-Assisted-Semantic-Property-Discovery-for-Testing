# AI-Assisted Semantic Property Discovery for Testing

**CS206 | Spring 2026**

---

## Project Overview

This project explores whether semantic properties proposed by an AI agent can be
transformed into executable property-based tests using Hypothesis. We processed
250 Python programs, each containing an intentional bug, and used AI to extract
semantic properties describing the intended correct behavior of each program.
Those properties were then used to generate and run Hypothesis tests.

---

## Repository Structure

```
cs206_project/
│
├── python_programs/              # 250 Python programs under test
│   ├── ad_mix.py
│   ├── adjust_allocation.py
│   └── ... (250 files total)
│
├── tests/                        # Generated Hypothesis test files (Part 2)
│   ├── test_ad_mix.py
│   ├── test_adjust_allocation.py
│   └── ... (250 files total)
│
├── semantic_properties.json      # Extracted properties from Part 1 (1,426 total)
│
├── generate_tests.py             # Script to generate Hypothesis tests via Groq API
├── run_tests.py                  # Script to run all tests and produce results report
│
├── test_results.json             # Raw test execution results (all 250 programs)
├── test_results.md               # Markdown summary of test results
│
└── README.md                     # This file
```

---

## Part 1 — Semantic Property Extraction

Properties were extracted from all 250 programs using **Claude (Anthropic)** via
manual prompting in a human-in-the-loop workflow.

### How it was done

1. Each program's source code was pasted into Claude along with a structured prompt
2. The AI identified structural elements: functions, branches, loops, early returns, raises
3. The AI extracted semantic properties describing **intended correct behavior** (not the bug)
4. Output was saved as a JSON array in `semantic_properties.json`

### Output format

Each property follows this schema:

```json
{
  "scope": "function | branch | loop | exception",
  "function": "<function name>",
  "condition": "<guard condition — only for branch/loop/exception>",
  "precondition": "<input precondition if any>",
  "property": "<short_snake_case_name>",
  "formal": "<semi-formal Python-like expression>"
}
```

### Stats

| Metric | Value |
|---|---|
| Total programs | 250 |
| Total properties | 1,426 |
| Average per program | 5.7 |
| Scopes covered | function, branch, loop, exception |

---

## Part 2 — Test Generation and Execution

### Step 1 — Generate tests

Tests were generated using the **Groq API** (llama-3.1-8b-instant, free tier).

**Setup:**

```bash
# Install dependencies
pip install groq tqdm hypothesis pytest pytest-timeout

# Set your Groq API key (get one free at console.groq.com)
export GROQ_API_KEY="gsk_..."   # Mac/Linux
set GROQ_API_KEY=gsk_...        # Windows

# Run generation (~10 minutes for 250 programs)
python generate_tests.py
```

This reads `semantic_properties.json` and `python_programs/`, calls Groq for each
program, and saves one `test_*.py` file per program into the `tests/` folder.
It checkpoints progress — safe to stop and re-run.

### Step 2 — Run tests

```bash
python run_tests.py
```

This runs all 250 test files using pytest, records pass/fail/error for each,
and saves results to `test_results.json` and `test_results.md`.

### Results summary

| Outcome | Programs |
|---|---|
| All tests passed | 5 |
| Partial pass | 113 |
| All tests failed | 105 |
| Collection errors | 25 |
| Timeout / error | 2 |
| **Total** | **250** |

Individual tests: **313 passed, 1,043 failed**

---

## Part 3 — Validation and Critical Analysis

See `part3_report.pdf` for the full analysis. Key findings:

- **~60% of failures** are bug-detecting — tests correctly catching the intentional bugs
- **25 collection errors** caused by AI using `st.integers(allow_nan=False)` — invalid parameter
- **Float precision failures** from missing `abs_tol` in `math.isclose()` assertions
- **A few wrong properties** where the AI described the bug instead of intended behavior

---

## Submission Structure

```
part_1.zip
├── semantic_properties.json
└── part1_report.md              # Includes methodology and prompts used

part_2.zip
├── tests/
│   └── test_*.py                # All 250 Hypothesis test files
├── generators_description.pdf
└── test_outcomes_summary.pdf

part_3.zip
└── part3_report.pdf             # Max 10 pages
```

---

## Dependencies

```
groq>=0.4.0
hypothesis>=6.100.0
pytest>=8.0.0
pytest-timeout>=2.3.0
tqdm>=4.66.0
```

Install all at once:

```bash
pip install groq hypothesis pytest pytest-timeout tqdm
```

---

## Tools Used

| Tool | Purpose |
|---|---|
| Claude (Anthropic) | Manual property extraction (Part 1) |
| Groq API — llama-3.1-8b-instant | Automated test generation (Part 2) |
| Hypothesis | Property-based test execution |
| pytest | Test runner |
