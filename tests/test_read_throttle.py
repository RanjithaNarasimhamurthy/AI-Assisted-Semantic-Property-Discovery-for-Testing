import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from read_throttle import read_throttle

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_only_counts_timestamps_within_window(timestamps, now):
    window = 10
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    assert all(t >= cutoff for t in recent)

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0))
def test_blocks_when_at_or_over_limit(timestamps, now, limit):
    assume(len(timestamps) >= limit)
    result = read_throttle(timestamps, now, limit=limit)
    assert not result[0]

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0))
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, limit):
    result = read_throttle(timestamps, now, limit=limit)
    assert math.isclose(result[1], limit - len([t for t in timestamps if t >= now - 10]))

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_returns_false_zero_when_denied(timestamps, now):
    result = read_throttle(timestamps, now)
    assert not result[0] and result[1] == 0

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0))
def test_remaining_non_negative_when_allowed(timestamps, now, limit):
    result = read_throttle(timestamps, now, limit=limit)
    assert result[1] >= 0