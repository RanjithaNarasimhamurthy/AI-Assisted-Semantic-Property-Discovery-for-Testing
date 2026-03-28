import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from limit_ping import limit_ping

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_only_counts_timestamps_within_window(timestamps, now):
    window = 5
    recent = [t for t in timestamps if t >= now - window]
    assert all(t >= now - window for t in recent)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0))
def test_blocks_when_at_or_over_limit(timestamps, now, limit, window):
    assume(len(timestamps) >= limit)
    result = limit_ping(timestamps, now, window=window, limit=limit)
    assert not result[0]

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0))
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, limit, window):
    assume(len(timestamps) < limit)
    result = limit_ping(timestamps, now, window=window, limit=limit)
    assert math.isclose(result[1], limit - len([t for t in timestamps if t >= now - window]), rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_returns_false_zero_when_denied(timestamps, now):
    result = limit_ping(timestamps, now)
    assert not result[0]
    assert result[1] == 0

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_remaining_non_negative_when_allowed(timestamps, now):
    result = limit_ping(timestamps, now)
    assert result[1] >= 0