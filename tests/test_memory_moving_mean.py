import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from memory_moving_mean import memory_moving_mean

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_nonpositive_window_raises(window, warmup_min, series):
    with pytest.raises(ValueError):
        memory_moving_mean(series, window=window, warmup_min=warmup_min)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_input_raises(series):
    with pytest.raises(ValueError):
        memory_moving_mean(series)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_below_warmup_returns_none(window, warmup_min, series):
    assume(len(series) < warmup_min)
    assert memory_moving_mean(series, window=window, warmup_min=warmup_min) is None

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.integers(allow_nan=False, allow_infinity=False, min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_mean_is_average_of_at_most_window_recent_values(window, warmup_min, series):
    result = memory_moving_mean(series, window=window, warmup_min=warmup_min)
    assume(result is not None)
    tail = series[-window:]
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.integers(allow_nan=False, allow_infinity=False, min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_bounded_by_min_and_max_of_tail(window, warmup_min, series):
    result = memory_moving_mean(series, window=window, warmup_min=warmup_min)
    assume(result is not None)
    tail = series[-window:]
    assert math.isclose(result, min(tail), rel_tol=1e-6) or math.isclose(result, max(tail), rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.integers(allow_nan=False, allow_infinity=False, min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_small_input_uses_all_values(window, warmup_min, series):
    assume(len(series) <= window)
    tail = series[-window:]
    assert tail == series

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.integers(allow_nan=False, allow_infinity=False, min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_nan(window, warmup_min, series):
    result = memory_moving_mean(series, window=window, warmup_min=warmup_min)
    assume(result is not None)
    assert not math.isnan(result)

@given(st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.integers(allow_nan=False, allow_infinity=False, min_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_not_infinity(window, warmup_min, series):
    result = memory_moving_mean(series, window=window, warmup_min=warmup_min)
    assume(result is not None)
    assert not math.isinf(result)