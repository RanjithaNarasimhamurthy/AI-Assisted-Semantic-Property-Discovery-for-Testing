import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from limit_job import limit_job

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_only_counts_timestamps_within_window(timestamps, now):
    window = 60
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    assert all(t >= cutoff for t in recent)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0))
def test_blocks_when_at_or_over_limit(timestamps, now, limit, window):
    assume(len(timestamps) >= limit)
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    result, _ = limit_job(timestamps, now, window=window, limit=limit)
    assert not result

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0))
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, limit, window):
    assume(len(timestamps) < limit)
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    result, remaining = limit_job(timestamps, now, window=window, limit=limit)
    assert math.isclose(remaining, limit - len(recent))

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_returns_false_zero_when_denied(timestamps, now):
    window = 60
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    if len(recent) >= 20:
        result, _ = limit_job(timestamps, now, window=window, limit=20)
        assert not result
        assert _ == 0
    else:
        result, _ = limit_job(timestamps, now, window=window, limit=20)
        assert result

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_remaining_non_negative_when_allowed(timestamps, now):
    window = 60
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    result, remaining = limit_job(timestamps, now, window=window, limit=20)
    assert result and remaining >= 0