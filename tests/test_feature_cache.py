import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from feature_cache import feature_cache

@given(st.none() | st.integers(), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_missing_key_returns_none_or_default(key, now):
    cache = {}
    assert feature_cache(cache, key, now) is None

@given(st.text(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_expired_entry_returns_none(key, now, expires_at):
    assume(now >= expires_at)
    cache = {key: (None, expires_at)}
    assert feature_cache(cache, key, now) is None

@given(st.text(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_valid_entry_returns_stored_value(key, now, expires_at):
    assume(now < expires_at)
    cache = {key: (f"value_{key}", expires_at)}
    assert math.isclose(feature_cache(cache, key, now), f"value_{key}")

@given(st.text(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_boundary_expiry_treated_as_expired(key, now, expires_at):
    assume(now == expires_at)
    cache = {key: (f"value_{key}", expires_at)}
    assert feature_cache(cache, key, now) is None

@given(st.none() | st.text(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_result_is_none_or_stored_value(key, now, expires_at):
    assume(now < expires_at)
    cache = {st.text().map(lambda x: f"value_{x}").example: (f"value_{st.text().map(lambda x: x).example}", expires_at)}
    result = feature_cache(cache, st.text().map(lambda x: x).example, now)
    assert result is None or math.isclose(result, cache[st.text().map(lambda x: x).example][0])