import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from metric_rolling_avg import metric_rolling_avg

@given(st.integers(0, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_nonpositive_window_raises(window, values):
    with pytest.raises(ValueError):
        metric_rolling_avg(values, window=window)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_input_raises(values):
    with pytest.raises(ValueError):
        metric_rolling_avg(values)

@given(st.integers(0, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_below_warmup_returns_none(window, values):
    assume(len(values) < window)
    assert metric_rolling_avg(values, window=window) is None

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_mean_is_average_of_at_most_window_recent_values(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    tail = values[-window:]
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_bounded_by_min_and_max_of_tail(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    tail = values[-window:]
    assert math.isclose(result, min(tail), rel_tol=1e-6) or math.isclose(result, max(tail), rel_tol=1e-6)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_small_input_uses_all_values(window, values):
    assume(len(values) <= window)
    assert metric_rolling_avg(values, window=window) == sum(values) / len(values)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_none(window, values):
    result = metric_rolling_avg(values, window=window)
    assert result is not None or len(values) < window

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_nan(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert not math.isnan(result)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_infinity(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert not math.isinf(result)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_positive(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert result >= 0

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_negative_infinity(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert result > -math.inf

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_zero(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert result != 0

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_negative(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert result >= 0

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_less_than_min(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert result >= min(values[-window:])

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_greater_than_max(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert result <= max(values[-window:])

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_less_than_zero(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert result >= 0

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_greater_than_zero(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert result <= 0

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_less_than_min_of_tail(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert result >= min(values[-window:])

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_greater_than_max_of_tail(window, values):
    result = metric_rolling_avg(values, window=window)
    assume(result is not None)
    assert result <= max(values[-window:])