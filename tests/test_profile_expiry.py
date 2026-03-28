import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from profile_expiry import profile_expiry

@given(st.integers(), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_missing_key_returns_none_or_default(key, value, expires_at):
    entries = {k: (v, e) for k, (v, e) in zip(st.integers(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))) if k != key}
    assert profile_expiry(entries, key, 0) is None or profile_expiry(entries, key, 0) == value

@given(st.integers(), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_expired_entry_returns_none(key, value, expires_at):
    entries = {key: (value, expires_at)}
    assume(expires_at <= 0)
    assert profile_expiry(entries, key, expires_at) is None

@given(st.integers(), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_valid_entry_returns_stored_value(key, value, expires_at):
    entries = {key: (value, expires_at)}
    assume(expires_at > 0)
    assert math.isclose(profile_expiry(entries, key, expires_at - 1), value)

@given(st.integers(), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_boundary_expiry_treated_as_expired(key, value, expires_at):
    entries = {key: (value, expires_at)}
    assert profile_expiry(entries, key, expires_at) is None

@given(st.integers(), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_result_is_none_or_stored_value(key, value, expires_at):
    entries = {key: (value, expires_at)}
    assert profile_expiry(entries, key, expires_at) is None or math.isclose(profile_expiry(entries, key, expires_at), value)