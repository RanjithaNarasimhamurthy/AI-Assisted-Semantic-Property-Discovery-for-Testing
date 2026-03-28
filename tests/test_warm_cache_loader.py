import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from warm_cache_loader import warm_cache_loader

@pytest.mark.parametrize(
    "cache, key, now, expected",
    [
        (None, "key", 0, None),
        ({}, "key", 0, None),
        ({("value", 100)}, "key", 0, "value"),
        ({("value", 100)}, "key", 101, None),
    ],
)
def test_missing_key_returns_none_or_default(cache, key, now, expected):
    assert warm_cache_loader(cache, key, now) == expected

@given(key=st.text(), now=st.integers(), cache=st.one_of(st.none(), st.dictionaries(st.text(), st.tuples(st.text(), st.integers()))))
def test_expired_entry_returns_none(key, now, cache):
    if cache is None:
        cache = {}
    item = ("value", now - 1)
    cache[key] = item
    assert warm_cache_loader(cache, key, now) is None

@given(key=st.text(), now=st.integers(), cache=st.one_of(st.none(), st.dictionaries(st.text(), st.tuples(st.text(), st.integers()))))
def test_valid_entry_returns_stored_value(key, now, cache):
    if cache is None:
        cache = {}
    item = ("value", now + 1)
    cache[key] = item
    assert warm_cache_loader(cache, key, now) == "value"

@given(key=st.text(), now=st.integers(), cache=st.one_of(st.none(), st.dictionaries(st.text(), st.tuples(st.text(), st.integers()))), ttl=st.integers())
def test_boundary_expiry_treated_as_expired(key, now, cache, ttl):
    if cache is None:
        cache = {}
    item = ("value", now)
    cache[key] = item
    assert warm_cache_loader(cache, key, now, ttl=ttl) is None

@given(key=st.text(), cache=st.one_of(st.none(), st.dictionaries(st.text(), st.tuples(st.text(), st.integers()))), ttl=st.integers())
def test_result_is_none_or_stored_value(key, cache, ttl):
    if cache is None:
        cache = {}
    item = ("value", 100)
    cache[key] = item
    result = warm_cache_loader(cache, key, 50, ttl=ttl)
    assert result is None or result == "value"