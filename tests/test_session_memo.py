import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from session_memo import session_memo

@pytest.mark.parametrize("key, store, now, default, expected", [
    (st.just("key"), st.dictionaries(keys=st.just("key"), values=st.none()), st.floats(allow_nan=False, allow_infinity=False), st.none(), st.none()),
    (st.just("key"), st.dictionaries(keys=st.just("key"), values=st.none()), st.floats(allow_nan=False, allow_infinity=False), st.just(42), st.just(42)),
])
@given(key=st.text(), store=st.dictionaries(keys=st.text(), values=st.none()), now=st.floats(allow_nan=False, allow_infinity=False), default=st.none())
def test_missing_key_returns_none_or_default(key, store, now, default):
    result = session_memo(store, key, now, default=default)
    assert result is None or result == default

@pytest.mark.parametrize("key, store, now, default, expected", [
    (st.just("key"), st.dictionaries(keys=st.just("key"), values=st.tuples(st.none(), st.floats(allow_nan=False, allow_infinity=False))), st.floats(allow_nan=False, allow_infinity=False), st.none(), st.none()),
    (st.just("key"), st.dictionaries(keys=st.just("key"), values=st.tuples(st.none(), st.floats(allow_nan=False, allow_infinity=False))), st.floats(allow_nan=False, allow_infinity=False), st.just(42), st.just(42)),
])
@given(key=st.text(), store=st.dictionaries(keys=st.text(), values=st.tuples(st.none(), st.floats(allow_nan=False, allow_infinity=False))), now=st.floats(allow_nan=False, allow_infinity=False), default=st.none())
def test_expired_entry_returns_none(key, store, now, default):
    result = session_memo(store, key, now, default=default)
    assert result is None

@pytest.mark.parametrize("key, store, now, default, expected", [
    (st.just("key"), st.dictionaries(keys=st.just("key"), values=st.tuples(st.just(42), st.floats(allow_nan=False, allow_infinity=False))), st.floats(allow_nan=False, allow_infinity=False), st.none(), st.just(42)),
])
@given(key=st.text(), store=st.dictionaries(keys=st.text(), values=st.tuples(st.just(42), st.floats(allow_nan=False, allow_infinity=False))), now=st.floats(allow_nan=False, allow_infinity=False), default=st.none())
def test_valid_entry_returns_stored_value(key, store, now, default):
    result = session_memo(store, key, now, default=default)
    assert result == 42

@pytest.mark.parametrize("key, store, now, default, expected", [
    (st.just("key"), st.dictionaries(keys=st.just("key"), values=st.tuples(st.none(), st.floats(allow_nan=False, allow_infinity=False))), st.floats(allow_nan=False, allow_infinity=False), st.none(), st.none()),
    (st.just("key"), st.dictionaries(keys=st.just("key"), values=st.tuples(st.none(), st.floats(allow_nan=False, allow_infinity=False))), st.floats(allow_nan=False, allow_infinity=False), st.just(42), st.just(42)),
])
@given(key=st.text(), store=st.dictionaries(keys=st.text(), values=st.tuples(st.none(), st.floats(allow_nan=False, allow_infinity=False))), now=st.floats(allow_nan=False, allow_infinity=False), default=st.none())
def test_boundary_expiry_treated_as_expired(key, store, now, default):
    result = session_memo(store, key, now, default=default)
    assert result is None

@pytest.mark.parametrize("key, store, now, default, expected", [
    (st.just("key"), st.dictionaries(keys=st.just("key"), values=st.tuples(st.none(), st.floats(allow_nan=False, allow_infinity=False))), st.floats(allow_nan=False, allow_infinity=False), st.none(), st.none()),
    (st.just("key"), st.dictionaries(keys=st.just("key"), values=st.tuples(st.none(), st.floats(allow_nan=False, allow_infinity=False))), st.floats(allow_nan=False, allow_infinity=False), st.just(42), st.just(42)),
])
@given(key=st.text(), store=st.dictionaries(keys=st.text(), values=st.tuples(st.none(), st.floats(allow_nan=False, allow_infinity=False))), now=st.floats(allow_nan=False, allow_infinity=False), default=st.none())
def test_result_is_none_or_stored_value(key, store, now, default):
    result = session_memo(store, key, now, default=default)
    assert result is None or result == 42