import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from load_mix import load_mix

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_shape_mismatch_raises_value_error(current, target):
    with pytest.raises(ValueError):
        load_mix(current, target)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_input_raises_value_error(current):
    with pytest.raises(ValueError):
        load_mix(current, [])

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_output_preserves_length(current, target):
    result = load_mix(current, target)
    assert len(result) == len(current)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.floats(allow_nan=False, allow_infinity=False, min_value=0, max_value=1))
def test_output_moves_toward_target(current, target, damping):
    assume(0 < damping < 1)
    result = load_mix(current, target, damping=damping)
    for i in range(len(current)):
        assert math.isclose(abs(result[i] - target[i]), abs(current[i] - target[i]))

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.just(1.0))
def test_full_damping_reaches_target(current, target, damping):
    result = load_mix(current, target, damping=damping)
    for i in range(len(current)):
        assert math.isclose(result[i], target[i])

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.floats(allow_nan=False, allow_infinity=False, min_value=0, max_value=1))
def test_each_element_is_linear_blend(current, target, damping):
    result = load_mix(current, target, damping=damping)
    for i in range(len(current)):
        assert math.isclose(result[i], current[i] + (target[i] - current[i]) * damping)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.floats(allow_nan=False, allow_infinity=False, min_value=0, max_value=1))
def test_output_sum_normalized(current, target, damping):
    assume(sum(current) > 0)
    result = load_mix(current, target, damping=damping)
    assert math.isclose(sum(result), 1.0)