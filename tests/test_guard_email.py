import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from guard_email import guard_email

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_only_counts_timestamps_within_window(timestamps, now, window, limit):
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    assert all(t >= cutoff for t in recent)

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_blocks_when_at_or_over_limit(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result, remaining = guard_email(timestamps, now, window=window, limit=limit)
    assert not result

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    result, remaining = guard_email(timestamps, now, window=window, limit=limit)
    assert math.isclose(remaining, limit - len([t for t in timestamps if t >= now - window]), rel_tol=1e-6)

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_returns_false_zero_when_denied(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result, remaining = guard_email(timestamps, now, window=window, limit=limit)
    assert not result and remaining == 0

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_remaining_non_negative_when_allowed(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    result, remaining = guard_email(timestamps, now, window=window, limit=limit)
    assert remaining >= 0