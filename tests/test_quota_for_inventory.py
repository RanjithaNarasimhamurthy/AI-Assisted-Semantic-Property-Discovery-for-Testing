import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from quota_for_inventory import quota_for_inventory

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.integers(allow_nan=False, allow_infinity=False, min_value=0))
def test_negative_total_raises(total, weights, minimum):
    with pytest.raises(ValueError):
        quota_for_inventory(total, weights, minimum=minimum)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), min_size=1), st.integers(allow_nan=False, allow_infinity=False, min_value=0))
def test_empty_or_zero_weights_raises(total, weights, minimum):
    with pytest.raises(ValueError):
        quota_for_inventory(total, weights, minimum=minimum)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.integers(allow_nan=False, allow_infinity=False, min_value=-1))
def test_negative_minimum_raises(total, weights, minimum):
    with pytest.raises(ValueError):
        quota_for_inventory(total, weights, minimum=minimum)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.integers(allow_nan=False, allow_infinity=False, min_value=0))
def test_output_length_equals_weights_length(total, weights, minimum):
    result = quota_for_inventory(total, weights, minimum=minimum)
    assert len(result) == len(weights)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.integers(allow_nan=False, allow_infinity=False, min_value=0))
def test_each_allocation_at_least_minimum(total, weights, minimum):
    result = quota_for_inventory(total, weights, minimum=minimum)
    for i in range(len(weights)):
        assert result[i] >= minimum

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=2), st.integers(allow_nan=False, allow_infinity=False, min_value=0))
def test_allocations_proportional_to_weights(total, weights, minimum):
    assume(sum(weights) != 0)
    result = quota_for_inventory(total, weights, minimum=minimum)
    for i in range(len(weights)):
        for j in range(len(weights)):
            if weights[i] != 0 and weights[j] != 0:
                assert math.isclose(result[i] / result[j], weights[i] / weights[j], rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.integers(allow_nan=False, allow_infinity=False, min_value=0))
def test_zero_total_gives_all_minimum(total, weights, minimum):
    assume(total == 0)
    result = quota_for_inventory(total, weights, minimum=minimum)
    for i in range(len(weights)):
        assert result[i] == minimum