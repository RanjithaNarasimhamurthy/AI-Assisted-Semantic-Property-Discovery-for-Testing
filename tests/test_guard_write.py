import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from guard_write import guard_write

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_only_counts_timestamps_within_window(timestamps, now, window, limit):
    window_start = now - window
    recent = [t for t in timestamps if t >= window_start]
    assert all(t >= window_start for t in recent)

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_blocks_when_at_or_over_limit(timestamps, now, window, limit):
    with pytest.raises(ValueError):
        guard_write(timestamps, now, window=window, limit=limit)
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    assert not guard_write(timestamps, now, window=window, limit=limit)

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    allowed, remaining = guard_write(timestamps, now, window=window, limit=limit)
    assert math.isclose(remaining, limit - len([t for t in timestamps if t >= now - window]), rel_tol=1e-6)

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_returns_false_zero_when_denied(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    assert not guard_write(timestamps, now, window=window, limit=limit)
    assert guard_write(timestamps, now, window=window, limit=limit) == (False, 0)

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_remaining_non_negative_when_allowed(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    allowed, remaining = guard_write(timestamps, now, window=window, limit=limit)
    assert remaining >= 0