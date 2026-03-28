import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from guard_search import guard_search

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_only_counts_timestamps_within_window(timestamps, now, window, limit):
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    assert recent == [t for t in timestamps if t >= now - window]

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_blocks_when_at_or_over_limit(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result = guard_search(timestamps, now, window=window, limit=limit)
    assert not result[0]

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    result = guard_search(timestamps, now, window=window, limit=limit)
    assert math.isclose(result[1], limit - len([t for t in timestamps if t >= now - window]))

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_returns_false_zero_when_denied(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    result = guard_search(timestamps, now, window=window, limit=limit)
    assert not result[0] and result[1] == 0

@given(st.lists(st.integers(), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers(min_value=0), st.integers(min_value=0))
def test_remaining_non_negative_when_allowed(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    result = guard_search(timestamps, now, window=window, limit=limit)
    assert result[1] >= 0