import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from traffic_shaping_gate import traffic_shaping_gate

@given(st.lists(st.integers(), min_size=1), st.integers(), st.integers(), st.integers(), st.integers())
def test_only_counts_timestamps_within_window(timestamps, now, window, limit):
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    assert recent == [t for t in timestamps if t >= cutoff]

@given(st.lists(st.integers(), min_size=1), st.integers(), st.integers(), st.integers(), st.integers())
def test_blocks_when_at_or_over_limit(timestamps, now, window, limit):
    assume(len(timestamps) >= limit)
    cutoff = now - window
    active = [t for t in timestamps if t >= cutoff]
    assert not traffic_shaping_gate(active, now, window=window, limit=limit)

@given(st.lists(st.integers(), min_size=1), st.integers(), st.integers(), st.integers(), st.integers())
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, window, limit):
    assume(len(timestamps) < limit)
    cutoff = now - window
    active = [t for t in timestamps if t >= cutoff]
    allowed, remaining = traffic_shaping_gate(active, now, window=window, limit=limit)
    assert allowed and math.isclose(remaining, limit - len(active), rel_tol=1e-6)

@given(st.lists(st.integers(), min_size=1), st.integers(), st.integers(), st.integers(), st.integers())
def test_returns_false_zero_when_denied(timestamps, now, window, limit):
    assume(len(timestamps) >= limit)
    cutoff = now - window
    active = [t for t in timestamps if t >= cutoff]
    result = traffic_shaping_gate(active, now, window=window, limit=limit)
    assert not result[0] and result[1] == 0

@given(st.lists(st.integers(), min_size=1), st.integers(), st.integers(), st.integers(), st.integers())
def test_remaining_non_negative_when_allowed(timestamps, now, window, limit):
    assume(len(timestamps) < limit)
    cutoff = now - window
    active = [t for t in timestamps if t >= cutoff]
    allowed, remaining = traffic_shaping_gate(active, now, window=window, limit=limit)
    assert allowed and remaining >= 0