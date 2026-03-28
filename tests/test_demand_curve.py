import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from demand_curve import demand_curve

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_degenerate_segment_raises(x0, y0, x1, y1, x):
    assume(x0 == x1)
    with pytest.raises(ValueError):
        demand_curve(x0, y0, x1, y1, x)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_interpolation_formula_correct(x0, y0, x1, y1, x):
    assume(x0 != x1)
    t = (x - x0) / (x1 - x0)
    y = demand_curve(x0, y0, x1, y1, x)
    assert math.isclose(y, y0 + t * (y1 - y0), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_left_endpoint_returns_y0(x0, y0, x1, y1, x):
    assume(x == x0)
    assert math.isclose(demand_curve(x0, y0, x1, y1, x), y0, rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_right_endpoint_returns_y1(x0, y0, x1, y1, x):
    assume(x == x1)
    assert math.isclose(demand_curve(x0, y0, x1, y1, x), y1, rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_x_in_range_output_in_y_range(x0, y0, x1, y1, x):
    assume(x0 <= x <= x1)
    y = demand_curve(x0, y0, x1, y1, x, clamp=True)
    assert math.isclose(y, min(y0, y1), rel_tol=1e-6)
    assert math.isclose(y, max(y0, y1), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_no_clamp_allows_extrapolation(x0, y0, x1, y1, x):
    assume(x0 != x1)
    assume(clamp := False)
    t = (x - x0) / (x1 - x0)
    y = demand_curve(x0, y0, x1, y1, x, clamp=clamp)
    assert math.isclose(y, y0 + t * (y1 - y0), rel_tol=1e-6)