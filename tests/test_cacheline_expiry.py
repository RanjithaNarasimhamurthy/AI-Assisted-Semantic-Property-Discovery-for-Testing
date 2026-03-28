import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from cacheline_expiry import cacheline_expiry

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
@settings(max_examples=1000)
def test_missing_key_returns_none_or_default(cache, key, now):
    assume(key not in cache)
    result = cacheline_expiry(cache, key, now)
    assert result is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
@settings(max_examples=1000)
def test_expired_entry_returns_none(cache, key, now):
    assume(key in cache)
    item = cache[key]
    payload, ttl = item
    assume(now >= ttl)
    result = cacheline_expiry(cache, key, now)
    assert result is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
@settings(max_examples=1000)
def test_valid_entry_returns_stored_value(cache, key, now):
    assume(key in cache)
    item = cache[key]
    payload, ttl = item
    assume(now < ttl)
    result = cacheline_expiry(cache, key, now)
    assert result == payload

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
@settings(max_examples=1000)
def test_boundary_expiry_treated_as_expired(cache, key, now):
    assume(key in cache)
    item = cache[key]
    payload, ttl = item
    assume(now == ttl)
    result = cacheline_expiry(cache, key, now)
    assert result is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
@settings(max_examples=1000)
def test_result_is_none_or_stored_value(cache, key, now):
    result = cacheline_expiry(cache, key, now)
    if key in cache:
        item = cache[key]
        payload, _ = item
        assert result is None or result == payload
    else:
        assert result is None