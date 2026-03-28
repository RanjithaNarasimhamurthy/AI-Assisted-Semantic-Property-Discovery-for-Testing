import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from offer_expiry import offer_expiry

@given(st.integers(), st.integers(), st.integers())
def test_missing_key_returns_none_or_default(key, store, now):
    store = {k: (1, 1) for k in range(store)}
    result = offer_expiry(store, key, now)
    assert result is None or result == 1

@given(st.integers(), st.integers(), st.integers())
def test_expired_entry_returns_none(key, store, now):
    store = {k: (1, now) for k in range(store)}
    assume(now >= store[key][1])
    result = offer_expiry(store, key, now)
    assert result is None

@given(st.integers(), st.integers(), st.integers())
def test_valid_entry_returns_stored_value(key, store, now):
    store = {k: (1, now + 1) for k in range(store)}
    assume(now < store[key][1])
    result = offer_expiry(store, key, now)
    assert math.isclose(result, 1, rel_tol=1e-6)

@given(st.integers(), st.integers(), st.integers())
def test_boundary_expiry_treated_as_expired(key, store, now):
    store = {k: (1, now) for k in range(store)}
    result = offer_expiry(store, key, now)
    assert result is None

@given(st.integers(), st.integers(), st.integers())
def test_result_is_none_or_stored_value(key, store, now):
    store = {k: (1, now + 1) for k in range(store)}
    result = offer_expiry(store, key, now)
    assert result is None or math.isclose(result, 1, rel_tol=1e-6)