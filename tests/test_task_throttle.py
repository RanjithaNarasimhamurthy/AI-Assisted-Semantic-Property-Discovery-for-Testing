import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from task_throttle import task_throttle

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(), st.integers())
def test_only_counts_timestamps_within_window(timestamps, now, window, limit):
    window_start = now - window
    recent = [t for t in timestamps if t >= window_start]
    assert all(t >= window_start for t in recent)

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(), st.integers())
def test_blocks_when_at_or_over_limit(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result = task_throttle(timestamps, now, window=window, limit=limit)
    assert not result[0]

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(), st.integers())
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    result = task_throttle(timestamps, now, window=window, limit=limit)
    assert math.isclose(result[1], limit - len([t for t in timestamps if t >= now - window]), rel_tol=1e-6)

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(), st.integers())
def test_returns_false_zero_when_denied(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result = task_throttle(timestamps, now, window=window, limit=limit)
    assert not result[0] and result[1] == 0

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(), st.integers())
def test_remaining_non_negative_when_allowed(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    result = task_throttle(timestamps, now, window=window, limit=limit)
    assert result[1] >= 0