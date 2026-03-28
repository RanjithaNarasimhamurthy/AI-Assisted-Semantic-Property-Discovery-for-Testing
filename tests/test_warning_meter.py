import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from warning_meter import warning_meter

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x >= 0))
def test_counter_increments_by_one(counters, key, cap, prior_value):
    counters = dict(counters)
    counters.setdefault(key, prior_value)
    result = warning_meter(counters, key, cap=cap)
    assert math.isclose(result, counters.get(key, prior_value) + 1)

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_no_cap_always_increments(counters, key, cap):
    counters = dict(counters)
    counters.setdefault(key, 0)
    result = warning_meter(counters, key, cap=cap)
    assert result == counters.get(key, 0) + 1

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x >= 0))
def test_result_never_exceeds_cap(counters, key, cap, prior_value):
    counters = dict(counters)
    counters.setdefault(key, prior_value)
    warning_meter(counters, key, cap=cap)
    assume(cap is not None and prior_value > cap)
    assert counters.get(key, prior_value) <= cap

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_value_stored_in_dict(counters, key, cap):
    counters = dict(counters)
    counters.setdefault(key, 0)
    result = warning_meter(counters, key, cap=cap)
    assert counters.get(key, 0) == result

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x >= 0))
def test_result_clamped_at_cap_boundary(counters, key, cap, prior_value):
    counters = dict(counters)
    counters.setdefault(key, prior_value)
    warning_meter(counters, key, cap=cap)
    assume(cap is not None and prior_value == cap)
    assert counters.get(key, prior_value) == cap