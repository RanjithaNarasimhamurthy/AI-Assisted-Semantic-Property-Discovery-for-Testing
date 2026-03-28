import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from login_tally import login_tally

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_counter_increments_by_one(counters, key, prior_value):
    counters[key] = prior_value
    result = login_tally(counters, key)
    assert math.isclose(result, prior_value + 1)

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_no_cap_always_increments(counters, key, prior_value):
    counters[key] = prior_value
    result = login_tally(counters, key)
    assert result == prior_value + 1

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_never_exceeds_cap(counters, key, prior_value, cap):
    counters[key] = prior_value
    assume(cap is not None)
    result = login_tally(counters, key, cap=cap)
    assert result <= cap

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_value_stored_in_dict(counters, key, prior_value):
    counters[key] = prior_value
    result = login_tally(counters, key)
    assert counters[key] == result

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_clamped_at_cap_boundary(counters, key, prior_value, cap):
    counters[key] = prior_value
    assume(cap is not None and prior_value == cap)
    result = login_tally(counters, key, cap=cap)
    assert result == cap

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_cap_always_clamps(counters, key, prior_value, cap):
    counters[key] = prior_value
    assume(cap is not None and prior_value + 1 > cap)
    result = login_tally(counters, key, cap=cap)
    assert result == cap

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_cap_is_none_does_not_clamp(counters, key, prior_value):
    counters[key] = prior_value
    assume(cap is None)
    result = login_tally(counters, key)
    assert result == prior_value + 1