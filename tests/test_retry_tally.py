import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from retry_tally import retry_tally

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_counter_increments_by_one(counters, key, prior_value):
    counters = dict(counters)
    counters.setdefault(key, prior_value)
    result = retry_tally(counters, key)
    assert math.isclose(result, counters[key] + 1)

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_no_cap_always_increments(counters, key, prior_value):
    counters = dict(counters)
    counters.setdefault(key, prior_value)
    result = retry_tally(counters, key)
    assert math.isclose(result, prior_value + 1)

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_never_exceeds_cap(counters, key, prior_value, cap):
    counters = dict(counters)
    counters.setdefault(key, prior_value)
    assume(cap is not None)
    result = retry_tally(counters, key, cap=cap)
    assert math.isclose(result, min(prior_value + 1, cap))

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_value_stored_in_dict(counters, key, prior_value):
    counters = dict(counters)
    counters.setdefault(key, prior_value)
    result = retry_tally(counters, key)
    assert math.isclose(counters[key], result)

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_clamped_at_cap_boundary(counters, key, prior_value, cap):
    counters = dict(counters)
    counters.setdefault(key, prior_value)
    assume(cap is not None and prior_value + 1 == cap)
    result = retry_tally(counters, key, cap=cap)
    assert math.isclose(result, cap)