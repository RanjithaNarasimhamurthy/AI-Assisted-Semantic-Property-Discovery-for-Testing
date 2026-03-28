import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from bump_click import bump_click

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers())
def test_counter_increments_by_one(counters, key, cap):
    prior_value = counters.get(key, 0)
    result = bump_click(counters, key, cap=cap)
    assert result == prior_value + 1 or (cap is not None and result == cap)

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.none())
def test_no_cap_always_increments(counters, key, cap):
    prior_value = counters.get(key, 0)
    result = bump_click(counters, key, cap=cap)
    assert result == prior_value + 1

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers())
def test_result_never_exceeds_cap(counters, key, cap):
    assume(cap is not None)
    result = bump_click(counters, key, cap=cap)
    assert result <= cap

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers())
def test_value_stored_in_dict(counters, key, cap):
    result = bump_click(counters, key, cap=cap)
    assert counters[key] == result

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers())
def test_result_clamped_at_cap_boundary(counters, key, cap):
    assume(cap is not None)
    counters[key] = cap
    result = bump_click(counters, key, cap=cap)
    assert result == cap