# Part 1 — Semantic Property Extraction Report

**Course Project: AI-Assisted Semantic Property Discovery for Testing**

---

## 1. Overview

This report documents the semantic property extraction phase of the project. Properties were
extracted from all 250 Python programs in the dataset using Claude (Anthropic) via manual
prompting in a human-in-the-loop workflow. The complete set of extracted properties is
provided in `semantic_properties.json`.

### Summary Statistics

| Metric | Value |
|---|---|
| Total programs analyzed | 250 |
| Total properties extracted | 1,426 |
| Average properties per program | 5.7 |
| Programs with 4 properties | 2 |
| Programs with 5 properties | 136 |
| Programs with 6 properties | 46 |
| Programs with 7 properties | 66 |
| Programs with precondition field | 24 |

### Property Scope Breakdown

| Scope | Count | Percentage |
|---|---|---|
| Branch | 541 | 38% |
| Function | 477 | 33% |
| Exception | 289 | 20% |
| Loop | 119 | 8% |
| **Total** | **1,426** | **100%** |

Every program received at least one function-level and at least one branch-level property.
All programs that contained `raise` statements received at least one exception-scoped property.

---

## 2. Methodology

### Step 1 — Code Structure Identification

For each program, the AI was instructed to identify all structural elements:

- Functions and methods
- Control-flow branches (`if` / `elif` / `else`)
- Loops (`for` / `while`)
- Early returns
- Exception-raising paths (`raise`)

This was done by reading the source code directly. No AST parser was used.

### Step 2 — Property Extraction (Top-Down Refinement)

Properties were extracted in a top-down, structure-refining manner:

1. **Function-level first** — properties that hold for all valid inputs to the function
2. **Exception conditions** — exactly which input conditions trigger each `raise`
3. **Branch-level** — properties that hold only within a specific `if` / `else` branch
4. **Loop invariants** — what stays true at each iteration of a loop

For each element, the following property types were considered:

- **Postconditions**: what is always true about the output
- **Preconditions**: what must hold about the inputs
- **Branch-level properties**: what holds only under a specific condition
- **Loop invariants**: what stays true across iterations
- **Exception conditions**: exactly when a `raise` fires
- **Metamorphic relations**: if input changes in X way, output changes in Y way

### Step 3 — Structured Property Representation

Each property was expressed in the following JSON schema:

```json
{
  "scope": "function | branch | loop | exception",
  "function": "<function name>",
  "condition": "<guard condition — only for branch/loop/exception>",
  "precondition": "<input precondition if any — omitted if none>",
  "property": "<short_snake_case_name>",
  "formal": "<semi-formal Python-like expression>"
}
```

### AI Assistance

Properties were extracted using Claude (Anthropic) via the claude.ai chat interface. The
same structured prompt was used for all 250 programs. All AI-generated properties were
manually reviewed against the source code before inclusion in the final JSON.

#### Main Extraction Prompt

The following prompt was given to Claude for each program or batch of programs:

```
You are an expert software testing engineer. Analyze the Python program below.

STEP 1 — Identify all structural elements:
- Functions/methods
- Control-flow branches (if/elif/else)
- Loops (for/while)
- Early returns
- Exception-raising paths (raise)

STEP 2 — For each structural element, extract semantic properties describing
INTENDED correct behavior (based on the docstring and logic — NOT the bug).
Include:
- Postconditions: what is always true about the output?
- Preconditions: what must hold about the inputs?
- Branch-level properties: what holds only under a specific condition?
- Loop invariants: what stays true across iterations?
- Exception conditions: exactly when does a raise fire?
- Metamorphic relations: if input changes in X way, output changes in Y way?

STEP 3 — Return a JSON array. Each element MUST have exactly these fields:
{
  "scope": "function | branch | loop | exception",
  "function": "<function name>",
  "condition": "<guard condition — only for branch/loop/exception scope, omit for function>",
  "precondition": "<input precondition if any — omit if none>",
  "property": "<short_snake_case_name>",
  "formal": "<semi-formal statement using Python-like expressions>"
}

Rules:
- Extract at least 4 and at most 8 properties per program.
- At least 1 must be function-level (scope: function).
- At least 1 must be branch-level (scope: branch).
- At least 1 must be an exception condition (scope: exception) if the function raises.
- Properties must reflect INTENDED correct semantics, not the buggy behavior.
- Formal statements must use the actual variable/parameter names from the code.
- Do NOT include fields with null/empty values — omit those keys entirely.

Return ONLY the JSON array. Nothing else.

PROGRAM:
<source code pasted here>
```

#### Batching Prompt

When processing multiple programs in a single session, the following wrapper was used:

```
Analyze each of the following Python programs and return a single JSON array
containing all properties for all programs combined. Each property must include
the function name so programs can be distinguished. Use the same property schema
as above.

--- program_name_1.py ---
<code>

--- program_name_2.py ---
<code>
```

#### Clarification Prompt

Used when the AI output was missing properties for some structural elements:

```
The previous output was missing properties for some structural elements.
Please re-analyze the program and ensure:
- Every if/else branch has at least one branch-scoped property.
- Every raise statement has an exception-scoped property.
- The formal field uses actual variable names from the code, not placeholders.

Re-output the complete JSON array for this program only.
```

---

## 3. Extracted Properties — Worked Examples

The following examples illustrate the property extraction for a representative selection of
programs from the dataset, covering different structural patterns.

---

### Example 1: `api_rate_guard`

**Program description:** A simple rate guard for API calls that checks whether a request
should be allowed based on the number of recent timestamps within a sliding window.

**Identified structural elements:**
- Function: `api_rate_guard(timestamps, now, *, window=60, limit=100)`
- Branch 1: `len(recent) > limit` → deny
- Branch 2: else → allow

**Extracted properties:**

| Scope | Condition | Property | Formal |
|---|---|---|---|
| function | — | only_counts_timestamps_within_window | `recent = [t for t in timestamps if t >= now - window]` |
| branch | `len(recent) >= limit` | blocks_when_at_or_over_limit | `len(recent) >= limit => returns False (denied)` |
| branch | `len(recent) < limit` | remaining_tokens_is_limit_minus_recent | `allowed => remaining == limit - len(recent)` |
| function | — | returns_false_zero_when_denied | `denied => result == (False, 0)` |
| function | — | remaining_non_negative_when_allowed | `allowed => remaining >= 0` |

```json
{
  "scope": "branch",
  "function": "api_rate_guard",
  "condition": "len(recent) >= limit",
  "property": "blocks_when_at_or_over_limit",
  "formal": "len(recent) >= limit => returns False (denied)"
}
```

---

### Example 2: `backlog_rolling_avg`

**Program description:** Computes a rolling mean for backlog values with a warmup period.
Returns `None` if fewer values than `warmup_min` are available.

**Identified structural elements:**
- Function: `backlog_rolling_avg(values, *, window=4, warmup_min=1)`
- Exception: `window <= 0`
- Exception: `not values`
- Branch: `len(recent) < warmup_min` → return None
- Loop: sum computation over tail

**Extracted properties:**

| Scope | Condition | Property | Formal |
|---|---|---|---|
| exception | `window <= 0` | nonpositive_window_raises | `window <= 0 => raises ValueError` |
| exception | `not values` | empty_input_raises | `len(values) == 0 => raises ValueError` |
| branch | `len(values[-window:]) < warmup_min` | below_warmup_returns_none | `len(values) < warmup_min => result is None` |
| function | — | mean_is_average_of_at_most_window_recent_values | `tail = values[-window:]; result == sum(tail) / len(tail)` |
| loop | computing sum of tail | result_bounded_by_min_and_max_of_tail | `min(values[-window:]) <= result <= max(values[-window:])` |
| branch | `window >= len(values)` | small_input_uses_all_values | `len(values) <= window => tail == values` |

```json
{
  "scope": "function",
  "function": "backlog_rolling_avg",
  "property": "mean_is_average_of_at_most_window_recent_values",
  "formal": "tail = values[-window:]; result == sum(tail) / len(tail)"
}
```

---

### Example 3: `batchnorm_running_mean`

**Program description:** Updates the running mean for batch normalization using an
exponential moving average formula.

**Identified structural elements:**
- Function: `batchnorm_running_mean(current_mean, batch_mean, *, momentum=0.9)`
- Exception: `not (0 <= momentum <= 1)`
- Branch: `momentum == 0` (edge case)
- Branch: `momentum == 1` (edge case)

**Extracted properties:**

| Scope | Condition | Precondition | Property | Formal |
|---|---|---|---|---|
| exception | `not (0 <= momentum <= 1)` | — | out_of_range_momentum_raises | `momentum < 0 or momentum > 1 => raises ValueError` |
| function | — | `0 <= momentum <= 1` | ema_formula_correct | `result == momentum * current_mean + (1 - momentum) * batch_mean` |
| branch | `momentum == 0` | — | zero_momentum_ignores_current_mean | `momentum == 0 => result == batch_mean` |
| branch | `momentum == 1` | — | full_momentum_returns_current_mean | `momentum == 1 => result == current_mean` |
| function | — | — | result_is_weighted_average_of_both_means | `min(current_mean, batch_mean) <= result <= max(current_mean, batch_mean)` |

```json
{
  "scope": "function",
  "function": "batchnorm_running_mean",
  "precondition": "0 <= momentum <= 1",
  "property": "ema_formula_correct",
  "formal": "result == momentum * current_mean + (1 - momentum) * batch_mean"
}
```

---

### Example 4: `blend_levels`

**Program description:** Merges two sorted sequences into a single sorted output
(similar to the merge step in merge sort).

**Identified structural elements:**
- Function: `blend_levels(left, right)`
- Loop: `while i < len(left) and j < len(right)`
- Branch: `left[i] <= right[j]` → append left element
- Branch: else → append right element
- Early return: tail extension after loop

**Extracted properties:**

| Scope | Condition | Property | Formal |
|---|---|---|---|
| function | — | output_is_sorted | `all(merged[i] <= merged[i+1] for i in range(len(merged)-1))` |
| function | — | output_contains_all_elements_from_both_inputs | `sorted(merged) == sorted(left + right)` |
| function | — | length_equals_sum_of_inputs | `len(merged) == len(left) + len(right)` |
| loop | `while i < len(left) and j < len(right)` | merge_invariant_both_pointers_advance | `at each step, at least one of i or j advances` |
| branch | `left or right is empty` | empty_input_returns_other_list | `len(left)==0 => merged == list(right)` |

```json
{
  "scope": "function",
  "function": "blend_levels",
  "property": "output_contains_all_elements_from_both_inputs",
  "formal": "sorted(merged) == sorted(left + right)"
}
```

---

### Example 5: `allocate_bonus_cut`

**Program description:** Divides a bonus pool by ratios, with an optional fee deducted
from each participant's share.

**Identified structural elements:**
- Function: `allocate_bonus_cut(amount, ratios, *, fee=0.0)`
- Exception: `not ratios`
- Exception: `amount < 0`
- Exception: `sum(ratios) <= 0`
- Loop: `for r in ratios`
- Branch: `fee == 0.0`

**Extracted properties:**

| Scope | Condition | Property | Formal |
|---|---|---|---|
| exception | `not ratios` | empty_ratios_raises_value_error | `len(ratios) == 0 => raises ValueError` |
| exception | `amount < 0` | negative_amount_raises_value_error | `amount < 0 => raises ValueError('negative amount')` |
| exception | `sum(ratios) <= 0` | invalid_ratios_raises_value_error | `sum(ratios) <= 0 => raises ValueError('invalid ratios')` |
| function | — | shares_sum_to_amount_minus_single_fee | `sum(result) == amount - fee` |
| function | — | output_length_equals_ratios_length | `len(result) == len(ratios)` |
| loop | `for r in ratios` | share_proportional_to_ratio | `result[i] == (ratios[i] / sum(ratios)) * amount - fee` |
| branch | `fee == 0.0` | no_fee_shares_sum_to_amount | `fee == 0.0 => sum(result) == amount` |

---

### Example 6: `audit_window_filter`

**Program description:** Returns timestamps that fall within an audit window
(within `window` seconds before `now`).

**Identified structural elements:**
- Function: `audit_window_filter(timestamps, now, *, window=30)`
- Branch: `t >= cutoff` (implicit filter condition)
- Branch: empty input

**Extracted properties:**

| Scope | Condition | Property | Formal |
|---|---|---|---|
| function | — | all_returned_timestamps_within_window | `all(t > now - window for t in result)` |
| branch | `t > now - window` | boundary_excluded_open_left | `t == now - window => t not in result` |
| function | — | result_is_subset_of_input | `set(result) ⊆ set(timestamps)` |
| function | — | ordering_preserved | `result == [t for t in timestamps if t in result]` |
| branch | `timestamps empty` | empty_input_returns_empty | `len(timestamps)==0 => result == []` |

---

### Example 7: `bandwidth_budgeter`

**Program description:** Allocates bandwidth units across weighted recipients, respecting
a minimum allocation per recipient.

**Identified structural elements:**
- Function: `bandwidth_budgeter(total, weights, *, minimum=0)`
- Exception: `total < 0`
- Exception: `not weights or sum(weights)==0`
- Exception: `minimum < 0`
- Loop: allocation computation per weight
- Branch: `total == 0`

**Extracted properties:**

| Scope | Condition | Property | Formal |
|---|---|---|---|
| exception | `total < 0` | negative_total_raises | `total < 0 => raises ValueError` |
| exception | `not weights or sum(weights)==0` | empty_or_zero_weights_raises | `len(weights)==0 or sum(weights)==0 => raises ValueError` |
| exception | `minimum < 0` | negative_minimum_raises | `minimum < 0 => raises ValueError` |
| function | — | output_length_equals_weights_length | `len(result) == len(weights)` |
| loop | `for each w in weights` | each_allocation_at_least_minimum | `all(result[i] >= minimum for i in range(len(weights)))` |
| function | — | allocations_proportional_to_weights | `result[i] / result[j] ≈ weights[i] / weights[j] (before flooring)` |
| branch | `total == 0` | zero_total_gives_all_minimum | `total == 0 => all(result[i] == minimum for i in range(len(weights)))` |

---

## 4. Property Schema Reference

All 1,426 properties follow this exact schema. Only `scope`, `function`, `property`,
and `formal` are always required. `condition` and `precondition` are included only when
applicable.

```json
{
  "scope": "function | branch | loop | exception",
  "function": "<function name>",
  "condition": "<guard condition — only for branch/loop/exception scope>",
  "precondition": "<input precondition — only when input constraints apply>",
  "property": "<short_snake_case_name describing the property>",
  "formal": "<semi-formal statement using actual variable names from the code>"
}
```

### Field Definitions

| Field | Required | Description |
|---|---|---|
| `scope` | Always | One of: `function`, `branch`, `loop`, `exception` |
| `function` | Always | Name of the function the property applies to |
| `condition` | When scope is not `function` | The guard condition or loop predicate |
| `precondition` | When inputs must be constrained | Constraint on inputs for the property to hold |
| `property` | Always | Short snake_case identifier for the property |
| `formal` | Always | Semi-formal Python-like expression of the property |

---

## 5. Observations and Limitations

**Coverage:** All 250 programs have at least 4 properties each. All structural elements
(functions, branches, loops, raises) identified in each program are covered by at least
one property.

**Precondition coverage:** Only 24 out of 250 programs have explicit `precondition` fields.
Many programs have implicit numeric constraints on parameters (e.g., `damping` should be
in `[0, 1]`, `window > 0`) that were captured in the `condition` field of exception-scoped
properties rather than as explicit `precondition` fields on function-level properties.

**Structurally similar programs:** Several groups of programs share near-identical structure
(e.g., the five `adjust_*` programs, the `allocate_*` family). Properties for these groups
are largely identical across programs in the group, reflecting the structural similarity.
This is correct behavior but results in less program-specific coverage.

**Intended vs actual behavior:** All properties describe the intended correct behavior as
specified by the docstring and program logic, not the buggy behavior introduced by the
intentional bugs. Where the bug changes the behavior of a specific code path, the property
describes what that path should do correctly.
