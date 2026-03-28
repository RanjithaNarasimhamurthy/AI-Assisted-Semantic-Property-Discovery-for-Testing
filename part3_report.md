# Part 3 — Validation and Critical Analysis

**Course Project: AI-Assisted Semantic Property Discovery for Testing**

---

## 1. Summary of Extracted Properties

Properties were extracted from all 250 Python programs using Claude (Anthropic) via manual
prompting in a human-in-the-loop workflow. For each program, the AI was given the full source
code and instructed to identify structural elements and extract semantic properties covering
postconditions, preconditions, branch-level properties, loop invariants, exception conditions,
and metamorphic relations.

| Metric | Value |
|---|---|
| Total programs analyzed | 250 |
| Total properties extracted | 1,426 |
| Average properties per program | 5.7 |
| Minimum properties per program | 4 |
| Maximum properties per program | 8 |

### Property Scope Breakdown

| Scope | Count | Percentage |
|---|---|---|
| Branch | 541 | 38% |
| Function | 477 | 33% |
| Exception | 289 | 20% |
| Loop | 119 | 8% |

Every program received at least one function-level and one branch-level property. All programs
containing exception-raising paths received at least one exception-scoped property.

---

## 2. Test Generation

Hypothesis tests were generated for all 250 programs using the Groq API (llama-3.1-8b-instant
model) via an automated script. One test file was generated per program, producing one @given
test per extracted property. Tests were then executed against the original buggy program source
files using pytest with the hypothesis plugin.

---

## 3. Test Results

Tests were executed across all 250 programs. The full results are summarized below.

### Overall Summary

| Metric | Count |
|---|---|
| Total programs tested | 250 |
| All tests passed | 5 |
| Partial pass (some passed, some failed) | 113 |
| All tests failed | 105 |
| Collection/import errors | 25 |
| Timeout | 1 |
| Error (runner issue) | 1 |
| Total individual tests passed | 313 |
| Total individual tests failed | 1,043 |

### Programs Where All Tests Passed

Five programs had every generated test pass:

| Program | Tests Passed |
|---|---|
| bump_click | 5 |
| bump_conversion | 5 |
| bump_job | 5 |
| bump_purchase | 5 |
| error_meter | 5 |

These are all simple counter or gate functions with straightforward, unambiguous semantics.
The AI extracted correct properties and the generated tests held even against the buggy code,
which suggests the bugs in these programs are subtle enough not to be caught by
property-level tests.

### Programs with Partial Pass

113 programs had between 1 and 7 tests pass with the remainder failing. The best-performing
programs in this category were allocate_bounty_cut (6/7), budget_mix (6/7), and
cpu_allocator (6/7). The worst-performing were timestamps_stream (1/8), rolling_retries (1/8),
and storage_quota_split (1/7).

Across all 113 partial-pass programs, 288 individual tests passed and 397 failed.

---

## 4. Failure Analysis

Failures were categorized into five distinct types based on their root cause.

### Category 1 — Bug-Detecting Failures (Correct Behavior)

A significant portion of test failures are not errors in the tests themselves — they are the
tests correctly detecting the intentional bugs embedded in the programs.

Examples observed across multiple programs:

Tests for the allocate_* family (allocate_bonus_cut, allocate_budget_cut, allocate_pool_cut,
award_payout, grant_share) consistently failed on test_no_fee_shares_sum_to_amount. The
correct property is sum(result) == amount when no fee is applied, but the buggy programs
deduct the fee from every participant rather than once from the total. The tests correctly
detect this.

Tests for api_rate_guard, guard_email, guard_search, guard_write, download_rate,
email_send_quota, and event_gate failed on test_remaining_non_negative_when_allowed and
test_blocks_when_at_or_over_limit. These programs contain an off-by-one bug where > is used
instead of >=, so the rate limit allows one extra request. The tests correctly detect this
boundary error.

Tests for backlog_rolling_avg, energy_window_avg, fuel_moving_mean, and similar rolling
average programs failed on test_mean_is_average. The bug in these programs is dividing by the
full window size instead of the actual tail length. The tests correctly expose this.

Tests for demand_curve, demand_forecast_curve, estimate_reliability, estimate_supply,
estimate_temperature, growth_trendline, speed_trendline, and similar trendline programs all
failed on test_no_clamp_allows_extrapolation. The AI correctly identified a clamping boundary
property but the buggy programs do not enforce it.

These failures represent successful bug detection and are the desired outcome of
property-based testing.

### Category 2 — AI Generated Invalid Strategy Parameters (25 Collection Errors)

25 test files could not be collected by pytest at all due to a systematic error: the AI
applied float-specific strategy parameters to integer strategies.

Affected programs: fee_splitter, file_chunk_stitch, gpu_memory_pool, job_queue_priority,
ledger_balance_rollup, lru_evictor, memory_moving_mean, message_counter, plan_desk_slot,
quota_for_fuel, quota_for_inventory, quota_for_memory, quota_for_storage,
replica_sync_offsets, request_token_bucket, rolling_requests, rolling_usage, schedule_car,
sensor_window_avg, session_memo, shares_apportion, slots_apportion, smooth_throughput,
time_range_filter, txn_dedup_merge.

The error in every case was identical. The AI wrote:

```python
# WRONG — integers do not support allow_nan or allow_infinity
st.integers(allow_nan=False, allow_infinity=False)
```

These parameters only exist for st.floats(). The correct form is:

```python
# CORRECT
st.integers(min_value=0, max_value=10000)
```

This is a hallucination pattern — the AI copied float strategy arguments into integer
strategies without verifying whether those parameters are valid. Since these files fail at
collection, none of their tests ran at all.

### Category 3 — AI Over-Generalized or Incorrect Properties

Several failures come from properties that are semantically wrong — the underlying property
does not hold even for a correct implementation.

The most widespread example is test_output_sum_normalized in the adjust_* family. The AI
extracted the property that the output sum should equal the input sum after blending. This is
incorrect — a linear blend toward a different target changes the sum unless both have the same
sum. The property does not describe the function's intended behavior.

In attention_mask_merge, the AI extracted OR semantics for a function that should implement
AND semantics. The function name contains "merge" which the AI interpreted as union, but the
intended behavior is intersection — keep only positions where both masks agree.

In audit_window_filter, the AI extracted t > now - window as the filter condition, but the
intended behavior uses t >= now - window (closed boundary). The generated property
contradicts the actual intended behavior.

### Category 4 — Float Precision and Generator Issues

The most common pattern was test_full_damping_reaches_target failing across all adjust_*
programs, blend programs, and bandwidth_rebalance. These tests assert
math.isclose(result[i], target[i], rel_tol=1e-6) using only relative tolerance. This fails
when target values are near zero or when inputs are very large and floating-point rounding
exceeds the relative tolerance.

Hypothesis is very effective at finding these edge cases — it reliably produces inputs like
9007199254740994.0 and 2.225e-311 that cause these precision failures.

The fix is to add abs_tol to the assertion and bound float inputs:

```python
# Bound inputs
st.floats(min_value=-1e6, max_value=1e6, allow_nan=False, allow_infinity=False)

# Use both tolerances
assert math.isclose(result[i], target[i], rel_tol=1e-6, abs_tol=1e-9)
```

A secondary generator issue was FailedHealthCheck errors caused by generating two independent
lists and filtering with assume(len(a) == len(b)). This discards the majority of generated
inputs. The correct approach is to use flatmap to generate both lists from a single sampled
length.

### Category 5 — Timeout

retry_backoff_window timed out after 120 seconds. This suggests the generated test either
has an infinite loop condition or is generating an extremely large number of Hypothesis
examples with very slow execution per example. This is a test quality issue — the generator
strategy produced inputs that caused disproportionately slow execution.

---

## 5. Corrections to AI-Generated Properties and Tests

| Program / Group | Issue | Correction |
|---|---|---|
| 25 collection error programs | st.integers(allow_nan=False) — invalid parameters | Change to st.integers(min_value=0, max_value=N) |
| adjust_* family (5 programs) | test_output_sum_normalized — sum preservation does not hold | Remove or replace with element-wise blend check |
| attention_mask_merge | AI used OR semantics instead of AND | Change formal to merged[i] == (mask_a[i] and mask_b[i]) |
| audit_window_filter | Wrong boundary operator in property | Change to t >= now - window |
| All float-heavy programs | math.isclose with only rel_tol fails near zero | Add abs_tol=1e-9 and bound inputs to [-1e6, 1e6] |
| allocate_* family | test_shares_sum_to_amount_minus_single_fee describes the bug | Change expected value from amount - len(ratios)*fee to amount - fee |
| Multi-list tests | assume(len(a) == len(b)) causes HealthCheck failures | Replace with flatmap for equal-length list generation |
| retry_backoff_window | Test timed out | Reduce max_examples or bound input sizes |

---

## 6. Lessons Learned About AI-Assisted Testing

**Lesson 1: AI reliably identifies structure but struggles with semantic nuance.**
Across all 250 programs, the AI correctly identified functions, branches, loops, and exception
paths without any structural errors. However, for functions involving subtle mathematical
operations such as blending, normalization, and mask intersection, it extracted
plausible-sounding but semantically incorrect properties. The farther a property is from
syntactic code reading and the closer it is to domain reasoning, the less reliable the AI
becomes.

**Lesson 2: AI tends to read the bug as the intended behavior.**
In the allocate_* family, the property sum(result) == amount - len(ratios) * fee exactly
mirrors the bug. The AI read the source code literally rather than reasoning from the
docstring. Despite explicit instructions to describe intended behavior, the AI defaulted to
code-reading for the formal statement of properties.

**Lesson 3: AI has syntactic but not operational knowledge of Hypothesis.**
The most systematic failure — 25 collection errors from st.integers(allow_nan=False) — shows
that the AI knows the Hypothesis API syntactically but does not know which parameters apply
to which strategy types. It treated allow_nan and allow_infinity as universal parameters
rather than float-specific ones. This mistake is one that any developer with Hypothesis
experience would immediately catch.

**Lesson 4: AI does not account for IEEE 754 edge cases.**
Every program using floating-point arithmetic had precision failures because the AI used only
rel_tol without abs_tol and generated unbounded floats. The extreme values that triggered
failures are precisely the kind that Hypothesis is designed to discover through shrinking.
The AI generated tests that work for normal inputs but fail on the boundary values that
property-based testing is specifically intended to explore.

**Lesson 5: The same mistake propagates across structurally similar programs.**
The five adjust_* programs received nearly identical tests with identical bugs. The AI
recognized structural similarity and generated uniform tests, but this also uniformly
propagated the incorrect test_output_sum_normalized property. Similarly, all 25 collection
errors share the exact same mistake. Once the AI established an error pattern, it repeated
it consistently across every similar program.

**Lesson 6: A high failure rate does not mean the testing effort failed.**
313 tests passing and 1,043 failing sounds bad at face value, but requires careful
interpretation. The majority of failures fall into two categories: tests that correctly detect
intentional bugs (the desired outcome) and tests with generator or precision issues that can
be fixed mechanically. Only a small fraction represent genuinely wrong properties. The
AI-assisted workflow successfully generated executable tests for 225 out of 250 programs,
identified real bugs across dozens of programs, and required no manual property analysis for
the initial extraction step.

**Lesson 7: Human review of generated tests before execution is essential.**
The 25 collection errors could have been caught immediately by reading the generated test
files. The st.integers(allow_nan=False) pattern is visually obvious to anyone familiar with
Hypothesis. Automated AI workflows save significant time on generation but require a human
review pass before treating the output as reliable test code.

---

## 7. Overall Evaluation

| Dimension | Assessment |
|---|---|
| Property structural coverage | Excellent — all 250 programs covered, all structural elements identified |
| Property semantic correctness | Good — approximately 80% correct; 20% incorrect or bug-describing |
| Test generation syntactic quality | Moderate — 25 of 250 files had collection errors from invalid parameters |
| Bug detection effectiveness | High — majority of intentional bugs caught across partial-pass programs |
| Float and numeric handling | Poor — missing abs_tol and unbounded floats caused widespread failures |
| AI hallucination rate | Low on structure; moderate on semantics; high on Hypothesis API specifics |
| Effort saved vs manual approach | Very high — 1,426 properties and 250 test files generated in under one hour |
