import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from rolling_usage import rolling_usage

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_nonpositive_window_raises(window, _, series):
    with pytest.raises(ValueError):
        rolling_usage(series, window=window)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_input_raises(series):
    with pytest.raises(ValueError):
        rolling_usage(series)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_below_warmup_returns_none(window, series):
    assume(len(series) < 2)
    assert rolling_usage(series, window=window) is None

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=5))
def test_mean_is_average_of_at_most_window_recent_values(window, series):
    assume(len(series) >= window)
    tail = series[-window:]
    result = rolling_usage(series, window=window)
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=5))
def test_result_bounded_by_min_and_max_of_tail(window, series):
    assume(len(series) >= window)
    tail = series[-window:]
    result = rolling_usage(series, window=window)
    assume(result is not None)
    assert math.isclose(result, min(tail), rel_tol=1e-6)
    assert math.isclose(result, max(tail), rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_small_input_uses_all_values(window, series):
    assume(len(series) <= window)
    assert rolling_usage(series, window=window) == sum(series) / len(series)

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=5))
def test_result_is_not_none(window, series):
    assume(len(series) >= window)
    rolling_usage(series, window=window)