import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from plan_memo import plan_memo

@given(st.just(None), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_missing_key_returns_none_or_default(cache, key, now):
    assert plan_memo(cache, key, now) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_expired_entry_returns_none(entries, key, now):
    assume(key in entries)
    value, expires_at = entries[key]
    assume(now >= expires_at)
    assert plan_memo(entries, key, now) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_valid_entry_returns_stored_value(entries, key, now):
    assume(key in entries)
    value, expires_at = entries[key]
    assume(now < expires_at)
    assert math.isclose(plan_memo(entries, key, now), value)

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text())
def test_boundary_expiry_treated_as_expired(entries, key):
    assume(key in entries)
    value, expires_at = entries[key]
    assert plan_memo(entries, key, expires_at) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text())
def test_result_is_none_or_stored_value(entries, key):
    assert plan_memo(entries, key, 0) is None or plan_memo(entries, key, 0) == entries[key][0]