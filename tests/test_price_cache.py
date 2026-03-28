import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from price_cache import price_cache

@given(st.none() | st.integers(), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_missing_key_returns_none_or_default(key, cache, now):
    result = price_cache(cache, key, now)
    assert result is None or result is None

@given(st.text(), st.integers(), st.floats(allow_nan=False, allow_infinity=False))
def test_expired_entry_returns_none(key, cache, now):
    cache[key] = (1, now)
    assume(now >= cache[key][1])
    result = price_cache(cache, key, now)
    assert result is None

@given(st.text(), st.integers(), st.floats(allow_nan=False, allow_infinity=False))
def test_valid_entry_returns_stored_value(key, cache, now):
    cache[key] = (1, now)
    assume(now < cache[key][1])
    result = price_cache(cache, key, now)
    assert math.isclose(result, cache[key][0], rel_tol=1e-6)

@given(st.text(), st.integers(), st.floats(allow_nan=False, allow_infinity=False))
def test_boundary_expiry_treated_as_expired(key, cache, now):
    cache[key] = (1, now)
    result = price_cache(cache, key, now)
    assert result is None

@given(st.none() | st.integers(), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_result_is_none_or_stored_value(key, cache, now):
    result = price_cache(cache, key, now)
    assert result is None or (cache.get(key) is not None and math.isclose(result, cache[key][0], rel_tol=1e-6))