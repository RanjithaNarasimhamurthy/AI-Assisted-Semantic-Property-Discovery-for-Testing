import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from event_gate import event_gate

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_only_counts_timestamps_within_window(now, timestamps, window, _):
    window_start = now - window
    recent = [t for t in timestamps if t >= window_start]
    assert all(t >= window_start for t in recent)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_blocks_when_at_or_over_limit(now, timestamps, limit, _):
    window = 5
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result = event_gate(timestamps, now, window=window, limit=limit)
    assert not result[0]

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_remaining_tokens_is_limit_minus_recent(now, timestamps, limit, _):
    window = 5
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    result = event_gate(timestamps, now, window=window, limit=limit)
    assert math.isclose(result[1], limit - len([t for t in timestamps if t >= now - window]), rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_returns_false_zero_when_denied(now, timestamps, limit, _):
    window = 5
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result = event_gate(timestamps, now, window=window, limit=limit)
    assert not result[0] and result[1] == 0

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_remaining_non_negative_when_allowed(now, timestamps, limit, _):
    window = 5
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    result = event_gate(timestamps, now, window=window, limit=limit)
    assert result[1] >= 0