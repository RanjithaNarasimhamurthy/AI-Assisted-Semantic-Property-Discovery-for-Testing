import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from prediction_cache import prediction_cache

@given(st.just(None), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_missing_key_returns_none_or_default(store, key, now):
    result = prediction_cache(store, key, now)
    assert result is None or result is None

@given(st.just(None), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_expired_entry_returns_none(store, key, now):
    record = (None, now)
    store[key] = record
    result = prediction_cache(store, key, now + 1)
    assert result is None

@given(st.just(None), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_valid_entry_returns_stored_value(store, key, now):
    record = (1, now + 1)
    store[key] = record
    result = prediction_cache(store, key, now)
    assert math.isclose(result, 1, rel_tol=1e-6)

@given(st.just(None), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_boundary_expiry_treated_as_expired(store, key, now):
    record = (None, now)
    store[key] = record
    result = prediction_cache(store, key, now)
    assert result is None

@given(st.just(None), st.text(), st.floats(allow_nan=False, allow_infinity=False), st.integers(), st.integers())
def test_result_is_none_or_stored_value(store, key, now, value, deadline):
    record = (value, deadline)
    store[key] = record
    result = prediction_cache(store, key, now)
    assert result is None or math.isclose(result, value, rel_tol=1e-6)