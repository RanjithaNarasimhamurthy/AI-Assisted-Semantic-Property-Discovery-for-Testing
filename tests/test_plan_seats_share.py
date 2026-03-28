import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from plan_seats_share import plan_seats_share

@given(st.integers(min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False, min_value=0))
def test_negative_total_raises(total, weights, floor_to_int, minimum):
    with pytest.raises(ValueError):
        plan_seats_share(total, weights, floor_to_int=floor_to_int, minimum=minimum)

@given(st.integers(min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False, min_value=0))
def test_empty_or_zero_weights_raises(total, weights, floor_to_int, minimum):
    with pytest.raises(ValueError):
        plan_seats_share(total, weights, floor_to_int=floor_to_int, minimum=minimum)

@given(st.integers(min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False, min_value=0))
def test_negative_minimum_raises(total, weights, floor_to_int, minimum):
    with pytest.raises(ValueError):
        plan_seats_share(total, weights, floor_to_int=floor_to_int, minimum=minimum)

@given(st.integers(min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False, min_value=0))
def test_output_length_equals_weights_length(total, weights, floor_to_int, minimum):
    result = plan_seats_share(total, weights, floor_to_int=floor_to_int, minimum=minimum)
    assert len(result) == len(weights)

@given(st.integers(min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False, min_value=0))
def test_each_allocation_at_least_minimum(total, weights, floor_to_int, minimum):
    result = plan_seats_share(total, weights, floor_to_int=floor_to_int, minimum=minimum)
    for i in range(len(weights)):
        assume(weights[i] > 0)
        assert result[i] >= minimum

@given(st.integers(min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False, min_value=0))
def test_allocations_proportional_to_weights(total, weights, floor_to_int, minimum):
    result = plan_seats_share(total, weights, floor_to_int=floor_to_int, minimum=minimum)
    for i in range(len(weights)):
        for j in range(len(weights)):
            assume(weights[i] > 0 and weights[j] > 0)
            assert math.isclose(result[i] / result[j], weights[i] / weights[j], rel_tol=1e-6)

@given(st.integers(min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False, min_value=0))
def test_zero_total_gives_all_minimum(total, weights, floor_to_int, minimum):
    assume(total == 0)
    result = plan_seats_share(total, weights, floor_to_int=floor_to_int, minimum=minimum)
    for i in range(len(weights)):
        assert result[i] == minimum