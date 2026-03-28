import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from calibrate_quality import calibrate_quality

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_degenerate_segment_raises(x0, y0, x1, y1):
    assume(x0 == x1)
    with pytest.raises(ValueError):
        calibrate_quality(x0, y0, x1, y1, 0)

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_interpolation_formula_correct(x0, y0, x1, y1, x):
    assume(x0 != x1)
    t = (x - x0) / (x1 - x0)
    y = y0 + t * (y1 - y0)
    assert math.isclose(calibrate_quality(x0, y0, x1, y1, x, clamp=False), y, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_left_endpoint_returns_y0(x0, y0, x1, y1):
    assume(x0 != x1)
    assume(x0 <= x1)
    result = calibrate_quality(x0, y0, x1, y1, x0)
    assert math.isclose(result, y0, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_right_endpoint_returns_y1(x0, y0, x1, y1):
    assume(x0 != x1)
    assume(x0 <= x1)
    result = calibrate_quality(x0, y0, x1, y1, x1)
    assert math.isclose(result, y1, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_x_in_range_output_in_y_range(x0, y0, x1, y1, x):
    assume(x0 != x1)
    assume(x0 <= x1)
    assume(x0 <= x <= x1)
    result = calibrate_quality(x0, y0, x1, y1, x)
    assert min(y0, y1) <= result <= max(y0, y1)

@given(st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_no_clamp_allows_extrapolation(x0, y0, x1, y1, x):
    assume(x0 != x1)
    t = (x - x0) / (x1 - x0)
    y = y0 + t * (y1 - y0)
    result = calibrate_quality(x0, y0, x1, y1, x, clamp=False)
    assert math.isclose(result, y, rel_tol=1e-6)