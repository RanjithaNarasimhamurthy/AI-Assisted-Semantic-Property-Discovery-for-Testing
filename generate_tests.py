"""
generate_tests.py
=================
Part 2 — reads semantic properties JSON + program source code,
and uses Groq (free) to generate Hypothesis tests for each program.

Usage:
    python generate_tests.py

Outputs:
    tests/test_<program_name>.py   — one test file per program
    generation.log                 — progress + errors
"""

import os
import json
import time
import logging
from pathlib import Path
from collections import defaultdict

from groq import Groq
from tqdm import tqdm

# ─────────────────────────── Configuration ────────────────────────────────

PROGRAMS_DIR    = Path("python_programs")
PROPERTIES_FILE = Path("semantic_properties.json")
OUTPUT_DIR      = Path("tests")
LOG_FILE        = Path("generation.log")

# llama-3.1-8b-instant has much higher token limits than 70b on Groq free tier
MODEL            = "llama-3.1-8b-instant"
RATE_LIMIT_DELAY = 8.0    # wait 8s between calls to stay under token limits

# ──────────────────────────── Logging setup ───────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger(__name__)

# ──────────────────────────── Prompt ──────────────────────────────────────

SYSTEM_PROMPT = """You are an expert software testing engineer. You write clean, 
correct, executable Hypothesis property-based tests in Python. 

Always respond with ONLY valid Python code. No markdown, no explanation, no extra text.
The code must be directly runnable with: pytest test_file.py
"""

def build_test_prompt(func_name: str, source_code: str, properties: list[dict]) -> str:
    props_json = json.dumps(properties, indent=2)
    return f"""Generate Hypothesis property-based tests for the function below.

SOURCE CODE:
```python
{source_code}
```

SEMANTIC PROPERTIES TO TEST:
```json
{props_json}
```

INSTRUCTIONS:
1. Import the function at the top: from {func_name} import {func_name}
2. Write one @given test per property.
3. Name each test: test_<property_name>
4. For exception-scoped properties: use pytest.raises(ValueError) or pytest.raises(Exception).
5. For branch-scoped properties: use hypothesis.assume() to restrict inputs to the branch condition.
6. For function-scoped properties: test over the full valid input domain.
7. For loop-scoped properties: test the per-element invariant holds.
8. Use appropriate Hypothesis strategies (st.lists, st.floats, st.integers, st.just, etc.).
9. For floats, always use: allow_nan=False, allow_infinity=False
10. For properties involving sums/divisions, add assume() to avoid division-by-zero or overflow.
11. Use math.isclose() for float equality checks (rel_tol=1e-6).
12. Include all necessary imports at the top of the file.

Required imports to always include:
import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

Return ONLY the complete Python test file. No markdown fences.
"""

# ────────────────────────── Core generation ───────────────────────────────

def generate_tests(client: Groq, func_name: str,
                   source_code: str, properties: list[dict]) -> str:
    """Call Groq and return the generated test file as a string."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": build_test_prompt(func_name, source_code, properties)},
        ],
        temperature=0,
        max_tokens=2048,
    )
    raw = response.choices[0].message.content.strip()

    # Strip markdown fences if the model adds them despite instructions
    if raw.startswith("```"):
        lines = raw.splitlines()
        raw = "\n".join(
            line for line in lines
            if not line.startswith("```")
        ).strip()

    return raw


def validate_test_file(code: str, filename: str) -> bool:
    """Check the generated code is at least syntactically valid Python."""
    try:
        compile(code, filename, "exec")
        return True
    except SyntaxError as e:
        log.warning(f"[{filename}] Syntax error in generated test: {e}")
        return False


# ──────────────────────────── Main loop ───────────────────────────────────

def main():
    # ── Check API key ──────────────────────────────────────────────────────
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        log.error(
            "GROQ_API_KEY is not set.\n"
            "  1. Get a free key at: https://console.groq.com\n"
            "  2. Then run:\n"
            "       Mac/Linux:  export GROQ_API_KEY='gsk_...'\n"
            "       Windows:    set GROQ_API_KEY=gsk_..."
        )
        return

    # ── Load properties ────────────────────────────────────────────────────
    if not PROPERTIES_FILE.exists():
        log.error(f"{PROPERTIES_FILE} not found. Place your semantic_properties.json here.")
        return

    raw_props = json.loads(PROPERTIES_FILE.read_text())

    by_func: dict[str, list[dict]] = defaultdict(list)
    for p in raw_props:
        by_func[p["function"]].append(p)

    log.info(f"Loaded properties for {len(by_func)} programs.")

    # ── Init Groq client ───────────────────────────────────────────────────
    client = Groq(api_key=api_key)
    log.info(f"Using model: {MODEL}")

    # ── Create output directory ────────────────────────────────────────────
    OUTPUT_DIR.mkdir(exist_ok=True)

    # ── Collect all source files ───────────────────────────────────────────
    py_files = {f.stem: f for f in sorted(PROGRAMS_DIR.glob("*.py"))}

    programs = sorted(set(by_func.keys()) & set(py_files.keys()))
    missing_source = set(by_func.keys()) - set(py_files.keys())
    if missing_source:
        log.warning(f"{len(missing_source)} programs have no source file: {list(missing_source)[:5]}")

    log.info(f"Will generate tests for {len(programs)} programs.")

    # ── Track stats ────────────────────────────────────────────────────────
    success_count = 0
    skip_count    = 0
    fail_count    = 0
    failed_files  = []
    syntax_errors = []

    for func_name in tqdm(programs, desc="Generating tests"):
        out_file = OUTPUT_DIR / f"test_{func_name}.py"

        # ── Checkpoint: skip already-generated files ───────────────────────
        if out_file.exists():
            skip_count += 1
            log.info(f"[SKIP] test_{func_name}.py — already generated.")
            continue

        # ── Read source ────────────────────────────────────────────────────
        try:
            source_code = py_files[func_name].read_text(encoding="utf-8")
        except Exception as e:
            log.error(f"[READ ERROR] {func_name}.py: {e}")
            fail_count += 1
            failed_files.append(func_name)
            continue

        properties = by_func[func_name]

        # ── Call API with retry ────────────────────────────────────────────
        test_code = None
        for attempt in range(1, 4):
            try:
                test_code = generate_tests(client, func_name, source_code, properties)
                break

            except Exception as e:
                err_str = str(e).lower()
                if "429" in err_str or "rate" in err_str or "quota" in err_str:
                    # Longer waits: 2min, 4min, 6min
                    wait = 120 * attempt
                    log.warning(f"[{func_name}] Rate limited. Waiting {wait}s...")
                    time.sleep(wait)
                elif "401" in err_str or "auth" in err_str:
                    log.error("Invalid API key. Check your GROQ_API_KEY.")
                    return
                else:
                    log.warning(f"[{func_name}] Attempt {attempt}: Error — {e}")
                    time.sleep(5 * attempt)

        if test_code is None:
            log.error(f"[FAIL] {func_name} — all attempts failed.")
            fail_count += 1
            failed_files.append(func_name)
            continue

        # ── Syntax check ──────────────────────────────────────────────────
        if not validate_test_file(test_code, f"test_{func_name}.py"):
            syntax_errors.append(func_name)
            log.warning(f"[{func_name}] Saving despite syntax error for manual review.")

        # ── Save ──────────────────────────────────────────────────────────
        out_file.write_text(test_code)
        success_count += 1
        log.info(f"[OK] test_{func_name}.py — {len(properties)} properties → tests.")

        # ── Rate limit ────────────────────────────────────────────────────
        time.sleep(RATE_LIMIT_DELAY)

    # ── Summary ───────────────────────────────────────────────────────────
    log.info("=" * 60)
    log.info(f"Done.  Generated: {success_count}  Skipped: {skip_count}  Failed: {fail_count}")
    if syntax_errors:
        log.warning(f"Files with syntax errors (need manual fix): {syntax_errors}")
    if failed_files:
        log.warning(f"Failed: {failed_files}")
        log.warning("Re-run to retry failed files.")


if __name__ == "__main__":
    main()