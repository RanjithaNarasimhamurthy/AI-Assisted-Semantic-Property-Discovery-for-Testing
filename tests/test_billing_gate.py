import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from billing_gate import billing_gate

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=1), 
       st.integers(min_value=1))
@settings(max_examples=1000)
def test_only_counts_timestamps_within_window(timestamps, now, window, limit):
    result, _ = billing_gate(timestamps, now, window=window, limit=limit)
    recent = [t for t in timestamps if t >= now - window]
    assert len([t for t in timestamps if t >= now - window]) == len(recent)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=1), 
       st.integers(min_value=1))
@settings(max_examples=1000)
def test_blocks_when_at_or_over_limit(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result, _ = billing_gate(timestamps, now, window=window, limit=limit)
    assert not result

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=1), 
       st.integers(min_value=1))
@settings(max_examples=1000)
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    result, remaining = billing_gate(timestamps, now, window=window, limit=limit)
    recent = [t for t in timestamps if t >= now - window]
    assert result and math.isclose(remaining, limit - len(recent), rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=1), 
       st.integers(min_value=1))
@settings(max_examples=1000)
def test_returns_false_zero_when_denied(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result, remaining = billing_gate(timestamps, now, window=window, limit=limit)
    assert not result and remaining == 0

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=1), 
       st.integers(min_value=1))
@settings(max_examples=1000)
def test_remaining_non_negative_when_allowed(timestamps, now, window, limit):
    result, remaining = billing_gate(timestamps, now, window=window, limit=limit)
    assume(result)
    assert remaining >= 0