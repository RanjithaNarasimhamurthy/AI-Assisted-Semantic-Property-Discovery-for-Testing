import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from smooth_clicks import smooth_clicks

@given(st.integers(0, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_nonpositive_window_raises(values, window):
    with pytest.raises(ValueError):
        smooth_clicks(values, window=window)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_input_raises(values):
    with pytest.raises(ValueError):
        smooth_clicks(values)

@given(st.integers(0, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_below_warmup_returns_none(values, window):
    assume(len(values) < window)
    assert smooth_clicks(values, window=window) is None

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_mean_is_average_of_at_most_window_recent_values(values, window):
    result = smooth_clicks(values, window=window)
    assume(result is not None)
    tail = values[-window:]
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_bounded_by_min_and_max_of_tail(values, window):
    result = smooth_clicks(values, window=window)
    assume(result is not None)
    tail = values[-window:]
    assert math.isclose(result, min(tail), rel_tol=1e-6) or math.isclose(result, max(tail), rel_tol=1e-6)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_small_input_uses_all_values(values, window):
    assume(window >= len(values))
    assert smooth_clicks(values, window=window) == sum(values) / len(values)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_mean_is_average(values, window):
    result = smooth_clicks(values, window=window)
    assume(result is not None)
    assert math.isclose(result, sum(values[-window:]) / len(values[-window:]), rel_tol=1e-6)