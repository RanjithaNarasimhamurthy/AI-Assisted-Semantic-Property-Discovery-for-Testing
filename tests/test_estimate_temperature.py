import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from estimate_temperature import estimate_temperature

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_degenerate_segment_raises(x0, y0, x1, y1, x):
    assume(x0 == x1)
    with pytest.raises(ValueError):
        estimate_temperature(x0, y0, x1, y1, x)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_interpolation_formula_correct(x0, y0, x1, y1, x):
    assume(x0 != x1)
    t = (x - x0) / (x1 - x0)
    result = estimate_temperature(x0, y0, x1, y1, x)
    assert math.isclose(result, y0 + t * (y1 - y0), rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.just(0.0))
def test_left_endpoint_returns_y0(x0, y0, x1, y1, x):
    assume(x == x0)
    result = estimate_temperature(x0, y0, x1, y1, x)
    assert math.isclose(result, y0, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.just(1.0))
def test_right_endpoint_returns_y1(x0, y0, x1, y1, x):
    assume(x == x1)
    result = estimate_temperature(x0, y0, x1, y1, x)
    assert math.isclose(result, y1, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.booleans())
def test_x_in_range_output_in_y_range(x0, y0, x1, y1, x, clamp):
    assume(x0 <= x <= x1)
    result = estimate_temperature(x0, y0, x1, y1, x, clamp=clamp)
    if clamp:
        assert math.isclose(result, min(y0, y1), rel_tol=1e-6) or math.isclose(result, max(y0, y1), rel_tol=1e-6)
    else:
        t = (x - x0) / (x1 - x0)
        assert math.isclose(result, y0 + t * (y1 - y0), rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False), st.booleans())
def test_no_clamp_allows_extrapolation(x0, y0, x1, y1, x, clamp):
    assume(clamp == False)
    result = estimate_temperature(x0, y0, x1, y1, x, clamp=clamp)
    t = (x - x0) / (x1 - x0)
    assert math.isclose(result, y0 + t * (y1 - y0), rel_tol=1e-6)