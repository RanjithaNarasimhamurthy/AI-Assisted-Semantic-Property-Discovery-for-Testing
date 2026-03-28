import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from redis_like_expiry import redis_like_expiry

@given(st.just(None), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_missing_key_returns_none_or_default(cache, key, now):
    assert redis_like_expiry(cache, key, now) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_expired_entry_returns_none(store, key, now):
    item = store.get(key)
    if item is None:
        pytest.fail("Key not found in store")
    value, expires_at = item
    assume(now >= expires_at)
    assert redis_like_expiry(store, key, now) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_valid_entry_returns_stored_value(store, key, now):
    item = store.get(key)
    if item is None:
        pytest.fail("Key not found in store")
    value, expires_at = item
    assume(now < expires_at)
    assert math.isclose(redis_like_expiry(store, key, now), value)

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text())
def test_boundary_expiry_treated_as_expired(store, key):
    item = store.get(key)
    if item is None:
        pytest.fail("Key not found in store")
    value, expires_at = item
    assert redis_like_expiry(store, key, expires_at) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text())
def test_result_is_none_or_stored_value(store, key):
    item = store.get(key)
    if item is None:
        assert redis_like_expiry(store, key, 0) is None
    else:
        value, expires_at = item
        assert math.isclose(redis_like_expiry(store, key, 0), value) or redis_like_expiry(store, key, 0) is None