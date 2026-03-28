import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from coupons_apportion import coupons_apportion

@given(st.floats(min_value=-100, max_value=0, allow_nan=False, allow_infinity=False))
def test_negative_total_raises(total):
    with pytest.raises(ValueError):
        coupons_apportion(total, [1.0])

@given(st.lists(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), min_size=1, max_size=10).filter(lambda x: sum(x) == 0) | st.just([]))
def test_empty_or_zero_weights_raises(weights):
    with pytest.raises(ValueError):
        coupons_apportion(1.0, weights)

@given(st.floats(min_value=-100, max_value=0, allow_nan=False, allow_infinity=False), st.lists(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), min_size=1, max_size=10).filter(lambda x: sum(x) > 0))
def test_negative_minimum_raises(minimum, weights):
    with pytest.raises(ValueError):
        coupons_apportion(1.0, weights, minimum=minimum)

@given(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), st.lists(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), min_size=1, max_size=10).filter(lambda x: sum(x) > 0), st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False))
def test_output_length_equals_weights_length(total, weights, minimum):
    result = coupons_apportion(total, weights, minimum=minimum)
    assert len(result) == len(weights)

@given(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), st.lists(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), min_size=1, max_size=10).filter(lambda x: sum(x) > 0), st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False))
def test_each_allocation_at_least_minimum(total, weights, minimum):
    result = coupons_apportion(total, weights, minimum=minimum)
    assert all(r >= minimum for r in result)

@given(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), st.lists(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), min_size=2, max_size=10).filter(lambda x: sum(x) > 0), st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False))
def test_allocations_proportional_to_weights(total, weights, minimum):
    assume(total > 0)
    result = coupons_apportion(total, weights, minimum=minimum, floor_to_int=False)
    for i in range(len(weights)):
        for j in range(i+1, len(weights)):
            assume(weights[i] > 0 and weights[j] > 0)
            assert math.isclose(result[i] / result[j], weights[i] / weights[j], rel_tol=1e-6)

@given(st.just(0.0), st.lists(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), min_size=1, max_size=10).filter(lambda x: sum(x) > 0), st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False))
def test_zero_total_gives_all_minimum(total, weights, minimum):
    result = coupons_apportion(total, weights, minimum=minimum)
    assert all(r == minimum for r in result)