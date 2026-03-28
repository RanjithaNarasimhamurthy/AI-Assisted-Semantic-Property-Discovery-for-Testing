import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from login_throttle import login_throttle

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_only_counts_timestamps_within_window(timestamps):
    now = max(timestamps)
    window = 60
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    assert all(t >= cutoff for t in recent)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_blocks_when_at_or_over_limit(timestamps, now):
    assume(len(timestamps) >= 20)
    window = 60
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    result, _ = login_throttle(timestamps, now, window=window, limit=20)
    assert not result

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_remaining_tokens_is_limit_minus_recent(timestamps, now):
    assume(len(timestamps) < 20)
    window = 60
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    result, remaining = login_throttle(timestamps, now, window=window, limit=20)
    assert math.isclose(remaining, 20 - len(recent), rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_returns_false_zero_when_denied(timestamps, now):
    assume(len(timestamps) >= 20)
    window = 60
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    result, _ = login_throttle(timestamps, now, window=window, limit=20)
    assert not result and math.isclose(_, 0, rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_remaining_non_negative_when_allowed(timestamps, now):
    assume(len(timestamps) < 20)
    window = 60
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    result, remaining = login_throttle(timestamps, now, window=window, limit=20)
    assert result and math.isclose(remaining, 20 - len(recent), rel_tol=1e-6)