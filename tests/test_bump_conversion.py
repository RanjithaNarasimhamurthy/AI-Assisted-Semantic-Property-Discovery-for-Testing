import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from bump_conversion import bump_conversion

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers())
@settings(max_examples=1000)
def test_counter_increments_by_one(counters, key, increment):
    prior_value = counters.get(key, 0)
    result = bump_conversion(counters, key)
    assert result == prior_value + 1

@given(st.dictionaries(st.text(), st.integers()), st.text())
@settings(max_examples=1000)
def test_no_cap_always_increments(counters, key):
    prior_value = counters.get(key, 0)
    result = bump_conversion(counters, key)
    assert result == prior_value + 1

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers())
@settings(max_examples=1000)
def test_result_never_exceeds_cap(counters, key, cap):
    assume(cap is not None)
    prior_value = counters.get(key, 0)
    result = bump_conversion(counters, key, cap=cap)
    assert result <= cap

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers())
@settings(max_examples=1000)
def test_value_stored_in_dict(counters, key, cap):
    result = bump_conversion(counters, key, cap=cap)
    assert counters[key] == result

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers())
@settings(max_examples=1000)
def test_result_clamped_at_cap_boundary(counters, key, cap):
    assume(cap is not None)
    counters[key] = cap
    result = bump_conversion(counters, key, cap=cap)
    assert result == cap