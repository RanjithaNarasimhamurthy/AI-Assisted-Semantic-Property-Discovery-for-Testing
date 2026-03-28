import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from realign_cache import realign_cache

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_shape_mismatch_raises_value_error(current, target):
    with pytest.raises(ValueError):
        realign_cache(current, target)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_input_raises_value_error(current, target):
    with pytest.raises(ValueError):
        realign_cache(current, target)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_output_preserves_length(current, target):
    assert len(realign_cache(current, target)) == len(current)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.floats(allow_nan=False, allow_infinity=False, min_value=0, max_value=1))
def test_output_moves_toward_target(current, target, damping):
    assume(0 < damping < 1)
    result = realign_cache(current, target, damping=damping)
    for i in range(len(current)):
        assert math.isclose(result[i], current[i] + (target[i] - current[i]) * damping, rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.just(1.0))
def test_full_damping_reaches_target(current, target, damping):
    result = realign_cache(current, target, damping=damping)
    for i in range(len(current)):
        assert math.isclose(result[i], target[i], rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.floats(allow_nan=False, allow_infinity=False, min_value=0, max_value=1))
def test_each_element_is_linear_blend(current, target, damping):
    result = realign_cache(current, target, damping=damping)
    for i in range(len(current)):
        assert math.isclose(result[i], current[i] + (target[i] - current[i]) * damping, rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), 
       st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_output_sum_normalized(current, target):
    assume(sum(current) != 0)
    result = realign_cache(current, target)
    assert math.isclose(sum(result), 1.0, rel_tol=1e-6)