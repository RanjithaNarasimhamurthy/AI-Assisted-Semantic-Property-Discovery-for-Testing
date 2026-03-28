import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from percentile_estimator import percentile_estimator

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_values_raises(values):
    with pytest.raises(ValueError):
        percentile_estimator(values)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_out_of_range_q_raises(values, q):
    with pytest.raises(ValueError):
        percentile_estimator(values, q=q)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_q_zero_returns_minimum(values):
    assume(len(values) > 0)
    result = percentile_estimator(values)
    assert math.isclose(result, values[0], rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_q_one_returns_maximum(values):
    assume(len(values) > 0)
    result = percentile_estimator(values)
    assert math.isclose(result, values[-1], rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False, min_value=0, max_value=1))
def test_result_is_element_of_values(values, q):
    assume(len(values) > 0)
    assume(0 <= q <= 1)
    result = percentile_estimator(values, q=q)
    assert result in values