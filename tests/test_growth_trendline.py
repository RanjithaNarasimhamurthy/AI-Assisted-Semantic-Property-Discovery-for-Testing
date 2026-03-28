import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from growth_trendline import growth_trendline

@given(x0=st.integers(), y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.integers(), y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.integers())
@settings(max_examples=100)
def test_degenerate_segment_raises(x0, y0, x1, y1, x):
    with pytest.raises(ValueError):
        growth_trendline(x0, y0, x1, y1, x)

@given(x0=st.integers(), y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.integers(), y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.integers(), assume=lambda x0, x1: x0 != x1)
@settings(max_examples=100)
def test_interpolation_formula_correct(x0, y0, x1, y1, x):
    result = growth_trendline(x0, y0, x1, y1, x)
    t = (x - x0) / (x1 - x0)
    expected = y0 + t * (y1 - y0)
    assert math.isclose(result, expected, rel_tol=1e-6)

@given(x0=st.integers(), y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.integers(), y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.integers(), assume=lambda x0, x: x == x0)
@settings(max_examples=100)
def test_left_endpoint_returns_y0(x0, y0, x1, y1, x):
    result = growth_trendline(x0, y0, x1, y1, x)
    assert math.isclose(result, y0, rel_tol=1e-6)

@given(x0=st.integers(), y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.integers(), y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.integers(), assume=lambda x0, x: x == x1)
@settings(max_examples=100)
def test_right_endpoint_returns_y1(x0, y0, x1, y1, x):
    result = growth_trendline(x0, y0, x1, y1, x)
    assert math.isclose(result, y1, rel_tol=1e-6)

@given(x0=st.integers(), y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.integers(), y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.integers(), assume=lambda x0, x1: x0 <= x <= x1)
@settings(max_examples=100)
def test_x_in_range_output_in_y_range(x0, y0, x1, y1, x):
    result = growth_trendline(x0, y0, x1, y1, x, clamp=True)
    assert math.isclose(min(y0, y1), result, rel_tol=1e-6)
    assert math.isclose(result, max(y0, y1), rel_tol=1e-6)

@given(x0=st.integers(), y0=st.floats(allow_nan=False, allow_infinity=False),
       x1=st.integers(), y1=st.floats(allow_nan=False, allow_infinity=False),
       x=st.integers(), assume=lambda x0, x1: x < x0 or x > x1)
@settings(max_examples=100)
def test_no_clamp_allows_extrapolation(x0, y0, x1, y1, x):
    result = growth_trendline(x0, y0, x1, y1, x, clamp=False)
    t = (x - x0) / (x1 - x0)
    expected = y0 + t * (y1 - y0)
    assert math.isclose(result, expected, rel_tol=1e-6)