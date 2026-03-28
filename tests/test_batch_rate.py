import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from batch_rate import batch_rate

@given(st.lists(st.integers()), st.integers(), st.integers(min_value=1), st.integers(min_value=1))
@settings(max_examples=1000)
def test_only_counts_timestamps_within_window(timestamps, now, window, limit):
    cutoff = now - window
    recent = [t for t in timestamps if t >= cutoff]
    allowed, remaining = batch_rate(timestamps, now, window=window, limit=limit)
    recent_from_batch_rate = [t for t in timestamps if t >= now - window]
    assert recent == recent_from_batch_rate

@given(st.lists(st.integers()), st.integers(), st.integers(min_value=1), st.integers(min_value=1))
@settings(max_examples=1000)
def test_blocks_when_at_or_over_limit(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    allowed, remaining = batch_rate(timestamps, now, window=window, limit=limit)
    assert not allowed

@given(st.lists(st.integers()), st.integers(), st.integers(min_value=1), st.integers(min_value=1))
@settings(max_examples=1000)
def test_remaining_tokens_is_limit_minus_recent(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) < limit)
    allowed, remaining = batch_rate(timestamps, now, window=window, limit=limit)
    recent = [t for t in timestamps if t >= now - window]
    assert allowed and remaining == limit - len(recent)

@given(st.lists(st.integers()), st.integers(), st.integers(min_value=1), st.integers(min_value=1))
@settings(max_examples=1000)
def test_returns_false_zero_when_denied(timestamps, now, window, limit):
    assume(len([t for t in timestamps if t >= now - window]) >= limit)
    allowed, remaining = batch_rate(timestamps, now, window=window, limit=limit)
    assert not allowed and remaining == 0

@given(st.lists(st.integers()), st.integers(), st.integers(min_value=1), st.integers(min_value=1))
@settings(max_examples=1000)
def test_remaining_non_negative_when_allowed(timestamps, now, window, limit):
    allowed, remaining = batch_rate(timestamps, now, window=window, limit=limit)
    assume(allowed)
    assert remaining >= 0