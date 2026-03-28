import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from track_logout import track_logout

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_counter_increments_by_one(counters, key, prior_value):
    counters[key] = prior_value
    result = track_logout(counters, key)
    assert math.isclose(result, prior_value + 1)

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_no_cap_always_increments(counters, key, prior_value):
    counters[key] = prior_value
    result = track_logout(counters, key)
    assert result == prior_value + 1

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_never_exceeds_cap(counters, key, prior_value, cap):
    counters[key] = prior_value
    assume(cap is not None)
    result = track_logout(counters, key, cap=cap)
    assert result <= cap

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_value_stored_in_dict(counters, key, prior_value):
    counters[key] = prior_value
    result = track_logout(counters, key)
    assert counters[key] == result

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_clamped_at_cap_boundary(counters, key, prior_value, cap):
    counters[key] = prior_value
    assume(cap is not None)
    result = track_logout(counters, key, cap=cap)
    if prior_value == cap:
        assert result == cap
    else:
        assert result <= cap

def test_track_logout_cap_exceeded(capfd):
    counters = {'key': 10}
    with pytest.raises(ValueError):
        track_logout(counters, 'key', cap=10)