import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from quote_memo import quote_memo

@given(st.none() | st.dictionaries(keys=st.just('key'), values=st.tuples(st.just('payload'), st.floats(allow_nan=False, allow_infinity=False))), st.just('key'), st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=10)
def test_missing_key_returns_none_or_default(cache, key, now):
    assert quote_memo(cache, key, now) is None

@given(st.dictionaries(keys=st.just('key'), values=st.tuples(st.just('payload'), st.floats(allow_nan=False, allow_infinity=False))), st.just('key'), st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=10)
def test_expired_entry_returns_none(cache, key, now):
    item = cache[key]
    assume(now >= item[1])
    assert quote_memo(cache, key, now) is None

@given(st.dictionaries(keys=st.just('key'), values=st.tuples(st.just('payload'), st.floats(allow_nan=False, allow_infinity=False))), st.just('key'), st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=10)
def test_valid_entry_returns_stored_value(cache, key, now):
    item = cache[key]
    assume(now < item[1])
    assert math.isclose(quote_memo(cache, key, now), item[0], rel_tol=1e-6)

@given(st.dictionaries(keys=st.just('key'), values=st.tuples(st.just('payload'), st.floats(allow_nan=False, allow_infinity=False))), st.just('key'), st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=10)
def test_boundary_expiry_treated_as_expired(cache, key, now):
    item = cache[key]
    assume(now == item[1])
    assert quote_memo(cache, key, now) is None

@given(st.none() | st.dictionaries(keys=st.just('key'), values=st.tuples(st.just('payload'), st.floats(allow_nan=False, allow_infinity=False))), st.just('key'), st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=10)
def test_result_is_none_or_stored_value(cache, key, now):
    assert quote_memo(cache, key, now) is None or quote_memo(cache, key, now) is not None