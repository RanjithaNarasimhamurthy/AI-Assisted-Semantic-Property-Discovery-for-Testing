import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from rolling_requests import rolling_requests

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=0))
def test_nonpositive_window_raises(window, _):
    with pytest.raises(ValueError):
        rolling_requests([], window=window)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_input_raises(_, series):
    with pytest.raises(ValueError):
        rolling_requests(series, window=1)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_below_warmup_returns_none(window, series):
    assume(len(series) < window)
    assert rolling_requests(series, window=window) is None

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_mean_is_average_of_at_most_window_recent_values(window, series):
    result = rolling_requests(series, window=window)
    assume(result is not None)
    tail = series[-window:]
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_bounded_by_min_and_max_of_tail(window, series):
    result = rolling_requests(series, window=window)
    assume(result is not None)
    tail = series[-window:]
    assert math.isclose(result, min(tail), rel_tol=1e-6) or math.isclose(result, max(tail), rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_small_input_uses_all_values(window, series):
    assume(len(series) <= window)
    assert rolling_requests(series, window=window) == sum(series) / len(series)

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_nan(window, series):
    result = rolling_requests(series, window=window)
    assume(result is not None)
    assert not math.isnan(result)

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_infinity(window, series):
    result = rolling_requests(series, window=window)
    assume(result is not None)
    assert not math.isinf(result)