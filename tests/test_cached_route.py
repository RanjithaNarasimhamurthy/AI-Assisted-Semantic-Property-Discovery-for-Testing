import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from cached_route import cached_route

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
def test_missing_key_returns_none_or_default(entries, key, now):
    assume(key not in entries)
    assert cached_route(entries, key, now) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
def test_expired_entry_returns_none(entries, key, now):
    assume(key in entries)
    value, expires_at = entries[key]
    assume(now >= expires_at)
    assert cached_route(entries, key, now) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
def test_valid_entry_returns_stored_value(entries, key, now):
    assume(key in entries)
    value, expires_at = entries[key]
    assume(now < expires_at)
    assert cached_route(entries, key, now) == value

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
def test_boundary_expiry_treated_as_expired(entries, key, now):
    assume(key in entries)
    value, expires_at = entries[key]
    assume(now == expires_at)
    assert cached_route(entries, key, now) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.integers())), st.text(), st.integers())
def test_result_is_none_or_stored_value(entries, key, now):
    if key in entries:
        value, expires_at = entries[key]
        if now < expires_at:
            assert cached_route(entries, key, now) == value
        else:
            assert cached_route(entries, key, now) is None
    else:
        assert cached_route(entries, key, now) is None