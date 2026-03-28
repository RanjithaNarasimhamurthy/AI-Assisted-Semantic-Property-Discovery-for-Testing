import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from probability_curve import probability_curve

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_degenerate_segment_raises(x0, y0, x1, y1, x):
    assume(x0 == x1)
    with pytest.raises(ValueError):
        probability_curve(x0, y0, x1, y1, x)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.booleans())
def test_interpolation_formula_correct(x0, y0, x1, y1, x, clamp):
    assume(x0 != x1)
    t = (x - x0) / (x1 - x0)
    result = probability_curve(x0, y0, x1, y1, x, clamp=clamp)
    assert math.isclose(result, y0 + t * (y1 - y0), rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_left_endpoint_returns_y0(x0, y0, x1, y1, x):
    assume(x == x0)
    assert math.isclose(probability_curve(x0, y0, x1, y1, x), y0, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_right_endpoint_returns_y1(x0, y0, x1, y1, x):
    assume(x == x1)
    assert math.isclose(probability_curve(x0, y0, x1, y1, x), y1, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_x_in_range_output_in_y_range(x0, y0, x1, y1, x, clamp):
    assume(clamp and x0 <= x <= x1)
    result = probability_curve(x0, y0, x1, y1, x, clamp=clamp)
    assert math.isclose(min(y0, y1), result, rel_tol=1e-6)
    assert math.isclose(max(y0, y1), result, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.booleans())
def test_no_clamp_allows_extrapolation(x0, y0, x1, y1, x, clamp):
    assume(not clamp)
    assume(x0 != x1)
    result = probability_curve(x0, y0, x1, y1, x, clamp=clamp)
    t = (x - x0) / (x1 - x0)
    assert math.isclose(result, y0 + t * (y1 - y0), rel_tol=1e-6)