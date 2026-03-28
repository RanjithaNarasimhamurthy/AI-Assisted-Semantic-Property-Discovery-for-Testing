import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from calibrate_score import calibrate_score

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_degenerate_segment_raises(x0, y0, x1, y1, x):
    assume(x0 == x1)
    with pytest.raises(ValueError):
        calibrate_score(x0, y0, x1, y1, x)

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_interpolation_formula_correct(x0, y0, x1, y1, x):
    assume(x0 != x1)
    t = (x - x0) / (x1 - x0)
    y_expected = y0 + t * (y1 - y0)
    y_actual = calibrate_score(x0, y0, x1, y1, x, clamp=False)
    assert math.isclose(y_actual, y_expected, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_left_endpoint_returns_y0(x0, y0, x1, y1, x):
    assume(x0 != x1)
    assume(x == x0)
    y_actual = calibrate_score(x0, y0, x1, y1, x)
    assert math.isclose(y_actual, y0, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_right_endpoint_returns_y1(x0, y0, x1, y1, x):
    assume(x0 != x1)
    assume(x == x1)
    y_actual = calibrate_score(x0, y0, x1, y1, x)
    assert math.isclose(y_actual, y1, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_x_in_range_output_in_y_range(x0, y0, x1, y1, x):
    assume(x0 != x1)
    assume(x0 <= x <= x1)
    y_actual = calibrate_score(x0, y0, x1, y1, x)
    assert min(y0, y1) <= y_actual <= max(y0, y1)

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_no_clamp_allows_extrapolation(x0, y0, x1, y1, x):
    assume(x0 != x1)
    y_expected = y0 + (x - x0) / (x1 - x0) * (y1 - y0)
    y_actual = calibrate_score(x0, y0, x1, y1, x, clamp=False)
    assert math.isclose(y_actual, y_expected, rel_tol=1e-6)