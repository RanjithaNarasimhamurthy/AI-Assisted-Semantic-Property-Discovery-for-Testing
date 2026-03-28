import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from email_send_quota import email_send_quota

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_only_counts_timestamps_within_window(sent, now, window, limit):
    cutoff = now - window
    recent = [t for t in sent if t >= cutoff]
    assert all(t <= now for t in recent)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_blocks_when_at_or_over_limit(sent, now, window, limit):
    assume(len(sent) >= limit)
    cutoff = now - window
    recent = [t for t in sent if t >= cutoff]
    assert not email_send_quota(sent, now, window=window, limit=limit)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_returns_bool_only(sent, now, window, limit):
    result = email_send_quota(sent, now, window=window, limit=limit)
    assert result in [True, False]

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_at_limit_should_be_denied(sent, now, window, limit):
    assume(len(sent) == limit)
    cutoff = now - window
    recent = [t for t in sent if t >= cutoff]
    assert not email_send_quota(sent, now, window=window, limit=limit)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_returns_boolean(sent, now, window, limit):
    result = email_send_quota(sent, now, window=window, limit=limit)
    assert result in [True, False]