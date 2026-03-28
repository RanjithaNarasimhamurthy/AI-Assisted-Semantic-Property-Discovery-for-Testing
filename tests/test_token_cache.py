import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from token_cache import token_cache

@given(st.none() | st.integers(), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_missing_key_returns_none_or_default(key, now):
    cache = {}
    assert token_cache(cache, key, now) is None

@given(st.text(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_expired_entry_returns_none(key, now, expires_at):
    assume(now >= expires_at)
    cache = {key: (None, expires_at)}
    assert token_cache(cache, key, now) is None

@given(st.text(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_valid_entry_returns_stored_value(key, now, expires_at):
    assume(now < expires_at)
    cache = {key: (1, expires_at)}
    assert math.isclose(token_cache(cache, key, now), 1, rel_tol=1e-6)

@given(st.text(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_boundary_expiry_treated_as_expired(key, now, expires_at):
    assume(math.isclose(now, expires_at, rel_tol=1e-6))
    cache = {key: (1, expires_at)}
    assert token_cache(cache, key, now) is None

@given(st.none() | st.integers(), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_result_is_none_or_stored_value(key, now):
    cache = {}
    result = token_cache(cache, key, now)
    assert result is None or (result is not None and math.isclose(result, 1, rel_tol=1e-6))