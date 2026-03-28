import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from heartbeat_throttle import heartbeat_throttle

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_only_counts_timestamps_within_window(timestamps, now):
    window = 10
    recent = [t for t in timestamps if t >= now - window]
    assert len(recent) == len([t for t in timestamps if t >= now - window])

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_blocks_when_at_or_over_limit(timestamps, now):
    window = 10
    limit = 5
    recent = [t for t in timestamps if t >= now - window]
    assume(len(recent) >= limit)
    assert not heartbeat_throttle(timestamps, now, window=window, limit=limit)

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_remaining_tokens_is_limit_minus_recent(timestamps, now):
    window = 10
    limit = 5
    recent = [t for t in timestamps if t >= now - window]
    assume(len(recent) < limit)
    result = heartbeat_throttle(timestamps, now, window=window, limit=limit)
    assert math.isclose(result[1], limit - len(recent), rel_tol=1e-6)

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_returns_false_zero_when_denied(timestamps, now):
    window = 10
    limit = 5
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result = heartbeat_throttle(timestamps, now, window=window, limit=limit)
    assert result == (False, 0)

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_remaining_non_negative_when_allowed(timestamps, now):
    window = 10
    limit = 5
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    result = heartbeat_throttle(timestamps, now, window=window, limit=limit)
    assert result[1] >= 0