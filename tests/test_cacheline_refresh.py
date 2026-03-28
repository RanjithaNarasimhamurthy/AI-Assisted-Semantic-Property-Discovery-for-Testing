import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from cacheline_refresh import cacheline_refresh

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
@settings(max_examples=1000)
def test_missing_key_returns_none_or_default(store, key, now):
    assume(key not in store)
    result = cacheline_refresh(store, key, now)
    assert result is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
@settings(max_examples=1000)
def test_expired_entry_returns_none(store, key, now):
    assume(key in store)
    value, expires_at = store[key]
    assume(now >= expires_at)
    result = cacheline_refresh(store, key, now)
    assert result is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
@settings(max_examples=1000)
def test_valid_entry_returns_stored_value(store, key, now):
    assume(key in store)
    value, expires_at = store[key]
    assume(now < expires_at)
    result = cacheline_refresh(store, key, now)
    assert result == value

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
@settings(max_examples=1000)
def test_boundary_expiry_treated_as_expired(store, key, now):
    assume(key in store)
    value, expires_at = store[key]
    assume(now == expires_at)
    result = cacheline_refresh(store, key, now)
    assert result is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
@settings(max_examples=1000)
def test_result_is_none_or_stored_value(store, key, now):
    result = cacheline_refresh(store, key, now)
    if key in store:
        value, _ = store[key]
        assert result is None or result == value
    else:
        assert result is None