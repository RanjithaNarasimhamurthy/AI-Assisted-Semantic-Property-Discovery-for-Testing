import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from speed_trendline import speed_trendline

@given(x0=st.floats(allow_nan=False, allow_infinity=False),
       y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.floats(allow_nan=False, allow_infinity=False),
       y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.floats(allow_nan=False, allow_infinity=False))
def test_degenerate_segment_raises(x0, y0, x1, y1, x):
    assume(x0 == x1)
    with pytest.raises(ValueError):
        speed_trendline(x0, y0, x1, y1, x)

@given(x0=st.floats(allow_nan=False, allow_infinity=False),
       y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.floats(allow_nan=False, allow_infinity=False),
       y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.floats(allow_nan=False, allow_infinity=False))
def test_interpolation_formula_correct(x0, y0, x1, y1, x):
    assume(x0 != x1)
    ratio = (x - x0) / (x1 - x0)
    y = y0 + ratio * (y1 - y0)
    assert math.isclose(speed_trendline(x0, y0, x1, y1, x), y, rel_tol=1e-6)

@given(x0=st.floats(allow_nan=False, allow_infinity=False),
       y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.floats(allow_nan=False, allow_infinity=False),
       y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.floats(allow_nan=False, allow_infinity=False))
def test_left_endpoint_returns_y0(x0, y0, x1, y1, x):
    assume(x == x0)
    assert math.isclose(speed_trendline(x0, y0, x1, y1, x), y0, rel_tol=1e-6)

@given(x0=st.floats(allow_nan=False, allow_infinity=False),
       y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.floats(allow_nan=False, allow_infinity=False),
       y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.floats(allow_nan=False, allow_infinity=False))
def test_right_endpoint_returns_y1(x0, y0, x1, y1, x):
    assume(x == x1)
    assert math.isclose(speed_trendline(x0, y0, x1, y1, x), y1, rel_tol=1e-6)

@given(x0=st.floats(allow_nan=False, allow_infinity=False),
       y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.floats(allow_nan=False, allow_infinity=False),
       y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.floats(allow_nan=False, allow_infinity=False))
def test_x_in_range_output_in_y_range(x0, y0, x1, y1, x):
    assume(x0 <= x <= x1)
    assert math.isclose(speed_trendline(x0, y0, x1, y1, x, clamp=True), min(y0, y1), rel_tol=1e-6) or \
           math.isclose(speed_trendline(x0, y0, x1, y1, x, clamp=True), max(y0, y1), rel_tol=1e-6)

@given(x0=st.floats(allow_nan=False, allow_infinity=False),
       y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.floats(allow_nan=False, allow_infinity=False),
       y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.floats(allow_nan=False, allow_infinity=False))
def test_no_clamp_allows_extrapolation(x0, y0, x1, y1, x):
    assume(x0 != x1)
    ratio = (x - x0) / (x1 - x0)
    y = y0 + ratio * (y1 - y0)
    assert math.isclose(speed_trendline(x0, y0, x1, y1, x, clamp=False), y, rel_tol=1e-6)