import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from cached_inventory import cached_inventory

@given(st.dictionaries(st.text(), st.tuples(st.integers(), st.integers())), st.text(), st.integers())
@settings(max_examples=100)
def test_missing_key_returns_none_or_default(store, key, now):
    assume(key not in store)
    result = cached_inventory(store, key, now)
    assert result is None

@given(st.dictionaries(st.text(), st.tuples(st.integers(), st.integers())), st.text(), st.integers())
@settings(max_examples=100)
def test_expired_entry_returns_none(store, key, now):
    assume(key in store)
    value, deadline = store[key]
    assume(now >= deadline)
    result = cached_inventory(store, key, now)
    assert result is None

@given(st.dictionaries(st.text(), st.tuples(st.integers(), st.integers())), st.text(), st.integers())
@settings(max_examples=100)
def test_valid_entry_returns_stored_value(store, key, now):
    assume(key in store)
    value, deadline = store[key]
    assume(now < deadline)
    result = cached_inventory(store, key, now)
    assert result == value

@given(st.dictionaries(st.text(), st.tuples(st.integers(), st.integers())), st.text(), st.integers())
@settings(max_examples=100)
def test_boundary_expiry_treated_as_expired(store, key, now):
    assume(key in store)
    value, deadline = store[key]
    assume(now == deadline)
    result = cached_inventory(store, key, now)
    assert result is None

@given(st.dictionaries(st.text(), st.tuples(st.integers(), st.integers())), st.text(), st.integers())
@settings(max_examples=100)
def test_result_is_none_or_stored_value(store, key, now):
    value, deadline = store.get(key, (None, None))
    result = cached_inventory(store, key, now)
    if result is not None:
        assert result == value