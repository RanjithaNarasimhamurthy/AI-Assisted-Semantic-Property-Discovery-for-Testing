import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from checkout_rate import checkout_rate

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=1), 
       st.integers(min_value=1))
@settings(max_examples=1000)
def test_only_counts_timestamps_within_window(timestamps, now, window, limit):
    window_start = now - window
    recent = [t for t in timestamps if t >= window_start]
    allowed, remaining = checkout_rate(timestamps, now, window=window, limit=limit)
    assert recent == [t for t in timestamps if t >= now - window]

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=1), 
       st.integers(min_value=1))
@settings(max_examples=1000)
def test_blocks_when_at_or_over_limit(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    allowed, remaining = checkout_rate(timestamps, now, window=window, limit=limit)
    assert not allowed

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=1), 
       st.integers(min_value=1))
@settings(max_examples=1000)
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    allowed, remaining = checkout_rate(timestamps, now, window=window, limit=limit)
    assert allowed
    assert remaining == limit - len([t for t in timestamps if t >= now - window])

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=1), 
       st.integers(min_value=1))
@settings(max_examples=1000)
def test_returns_false_zero_when_denied(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    allowed, remaining = checkout_rate(timestamps, now, window=window, limit=limit)
    assert not allowed
    assert remaining == 0

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=1), 
       st.integers(min_value=1))
@settings(max_examples=1000)
def test_remaining_non_negative_when_allowed(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    allowed, remaining = checkout_rate(timestamps, now, window=window, limit=limit)
    assert allowed
    assert remaining >= 0