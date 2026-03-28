import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from quota_for_fuel import quota_for_fuel

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_negative_total_raises(total, weights, minimum):
    with pytest.raises(ValueError):
        quota_for_fuel(total, weights, minimum=minimum)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_empty_or_zero_weights_raises(weights, total, minimum):
    with pytest.raises(ValueError):
        quota_for_fuel(total, weights, minimum=minimum)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_negative_minimum_raises(total, weights, minimum):
    with pytest.raises(ValueError):
        quota_for_fuel(total, weights, minimum=minimum)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_output_length_equals_weights_length(total, weights, minimum):
    result = quota_for_fuel(total, weights, minimum=minimum)
    assert len(result) == len(weights)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_each_allocation_at_least_minimum(total, weights, minimum):
    result = quota_for_fuel(total, weights, minimum=minimum)
    for i in range(len(weights)):
        assert result[i] >= minimum

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=2), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=2), st.floats(allow_nan=False, allow_infinity=False))
def test_allocations_proportional_to_weights(total, weights1, weights2, minimum):
    assume(sum(weights1) != 0 and sum(weights2) != 0)
    result1 = quota_for_fuel(total, weights1, minimum=minimum)
    result2 = quota_for_fuel(total, weights2, minimum=minimum)
    for i in range(len(weights1)):
        assert math.isclose(result1[i] / result2[i], weights1[i] / weights2[i], rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_zero_total_gives_all_minimum(total, weights, minimum):
    assume(total == 0)
    result = quota_for_fuel(total, weights, minimum=minimum)
    for i in range(len(weights)):
        assert result[i] == minimum