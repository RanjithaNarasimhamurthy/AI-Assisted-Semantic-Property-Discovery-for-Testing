import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from ttl_snapshot_store import ttl_snapshot_store

@given(st.just(None), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_missing_key_returns_none_or_default(cache, key, now):
    assert ttl_snapshot_store(cache, key, now) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_expired_entry_returns_none(entries, key, now):
    assume(now >= entries[key][1])
    assert ttl_snapshot_store(entries, key, now) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_valid_entry_returns_stored_value(entries, key, now):
    assume(now < entries[key][1])
    assert math.isclose(ttl_snapshot_store(entries, key, now), entries[key][0])

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text())
def test_boundary_expiry_treated_as_expired(entries, key):
    assert ttl_snapshot_store(entries, key, entries[key][1]) is None

@given(st.dictionaries(st.text(), st.tuples(st.text(), st.floats(allow_nan=False, allow_infinity=False))), st.text())
def test_result_is_none_or_stored_value(entries, key):
    assert ttl_snapshot_store(entries, key, entries[key][1]) is None or math.isclose(ttl_snapshot_store(entries, key, entries[key][1]), entries[key][0])