import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from embedding_lookup_cache import embedding_lookup_cache

@given(st.just(None), st.integers(), st.integers())
def test_missing_key_returns_none_or_default(cache, key, now):
    result = embedding_lookup_cache(cache, key, now)
    assert result is None or result is None

@given(st.integers(), st.integers(), st.integers())
def test_expired_entry_returns_none(now, key, ttl):
    cache = {key: (1, now - ttl)}
    assume(now >= now - ttl)
    result = embedding_lookup_cache(cache, key, now)
    assert result is None

@given(st.integers(), st.integers(), st.integers())
def test_valid_entry_returns_stored_value(now, key, ttl):
    cache = {key: (1, now - ttl)}
    assume(now < now - ttl)
    result = embedding_lookup_cache(cache, key, now)
    assert math.isclose(result, 1, rel_tol=1e-6)

@given(st.integers(), st.integers(), st.integers())
def test_boundary_expiry_treated_as_expired(now, key, ttl):
    cache = {key: (1, now - ttl)}
    assume(now == now - ttl)
    result = embedding_lookup_cache(cache, key, now)
    assert result is None

@given(st.integers(), st.integers(), st.integers())
def test_result_is_none_or_stored_value(now, key, ttl):
    cache = {key: (1, now - ttl)}
    result = embedding_lookup_cache(cache, key, now)
    assert result is None or math.isclose(result, 1, rel_tol=1e-6)

@given(st.integers(), st.integers(), st.integers())
def test_ttl_default(ttl, key, now):
    cache = {key: (1, now - ttl)}
    result = embedding_lookup_cache(cache, key, now, ttl=ttl)
    assert math.isclose(result, 1, rel_tol=1e-6)

@given(st.integers(), st.integers(), st.integers())
def test_ttl_override(ttl, key, now):
    cache = {key: (1, now - ttl)}
    result = embedding_lookup_cache(cache, key, now, ttl=ttl * 2)
    assert math.isclose(result, 1, rel_tol=1e-6)