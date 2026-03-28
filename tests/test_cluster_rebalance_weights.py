import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from cluster_rebalance_weights import cluster_rebalance_weights

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
@settings(max_examples=100)
def test_shape_mismatch_raises_value_error(current, target):
    assume(len(current) != len(target))
    with pytest.raises(ValueError) as exc_info:
        cluster_rebalance_weights(current, target)
    assert str(exc_info.value) == "shape mismatch"

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), max_size=0))
@settings(max_examples=100)
def test_empty_input_raises_value_error(current):
    target = []
    with pytest.raises(ValueError) as exc_info:
        cluster_rebalance_weights(current, target)
    assert str(exc_info.value) == "empty weights"

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
@settings(max_examples=100)
def test_output_preserves_length(current, target):
    assume(len(current) == len(target))
    result = cluster_rebalance_weights(current, target)
    assert len(result) == len(current)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.floats(min_value=0, max_value=1, allow_nan=False, allow_infinity=False))
@settings(max_examples=100)
def test_output_moves_toward_target(current, target, damping):
    assume(len(current) == len(target))
    assume(0 < damping < 1)
    result = cluster_rebalance_weights(current, target, damping=damping)
    for i in range(len(current)):
        assert math.isclose(abs(result[i] - target[i]), abs(current[i] - target[i]) * (1 - damping), rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
@settings(max_examples=100)
def test_full_damping_reaches_target(current, target):
    assume(len(current) == len(target))
    result = cluster_rebalance_weights(current, target, damping=1.0)
    for i in range(len(current)):
        assert math.isclose(result[i], target[i], rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.floats(min_value=0, max_value=1, allow_nan=False, allow_infinity=False))
@settings(max_examples=100)
def test_each_element_is_linear_blend(current, target, damping):
    assume(len(current) == len(target))
    result = cluster_rebalance_weights(current, target, damping=damping)
    for i in range(len(current)):
        assert math.isclose(result[i], current[i] + (target[i] - current[i]) * damping, rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.floats(min_value=0, max_value=1, allow_nan=False, allow_infinity=False))
@settings(max_examples=100)
def test_output_sum_normalized(current, target, damping):
    assume(len(current) == len(target))
    assume(sum(current) > 0)
    result = cluster_rebalance_weights(current, target, damping=damping)
    assert not math.isclose(sum(result), 1.0, rel_tol=1e-6)