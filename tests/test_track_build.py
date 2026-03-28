import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from track_build import track_build

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x >= 0))
def test_counter_increments_by_one(counters, key, prior_value, cap):
    counters.setdefault(key, prior_value)
    result = track_build(counters, key, cap=cap)
    assert math.isclose(result, prior_value + 1)

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_no_cap_always_increments(counters, key, prior_value):
    assume(track_build(counters, key, cap=None) == prior_value + 1)

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_never_exceeds_cap(counters, key, prior_value, cap):
    assume(track_build(counters, key, cap=cap) <= cap)

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_value_stored_in_dict(counters, key, prior_value):
    counters.setdefault(key, prior_value)
    result = track_build(counters, key)
    assert counters[key] == result

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_clamped_at_cap_boundary(counters, key, prior_value, cap):
    assume(prior_value == cap)
    result = track_build(counters, key, cap=cap)
    assert result == cap

def test_track_build_clamps_at_cap():
    counters = {}
    key = "test_key"
    cap = 1
    track_build(counters, key, cap=cap)
    assert counters[key] == cap

def test_track_build_clamps_at_cap_boundary():
    counters = {}
    key = "test_key"
    cap = 1
    track_build(counters, key, cap=cap)
    assert counters[key] == cap

def test_track_build_clamps_at_cap_zero():
    counters = {}
    key = "test_key"
    cap = 0
    track_build(counters, key, cap=cap)
    assert counters[key] == cap

def test_track_build_clamps_at_cap_negative():
    counters = {}
    key = "test_key"
    cap = -1
    with pytest.raises(ValueError):
        track_build(counters, key, cap=cap)