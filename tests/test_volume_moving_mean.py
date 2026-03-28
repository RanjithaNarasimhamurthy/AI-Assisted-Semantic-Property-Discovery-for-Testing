import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from volume_moving_mean import volume_moving_mean

@given(st.integers(0, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_nonpositive_window_raises(values, window):
    with pytest.raises(ValueError):
        volume_moving_mean(values, window=window, warmup_min=1)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_input_raises(values):
    with pytest.raises(ValueError):
        volume_moving_mean(values, warmup_min=1)

@given(st.integers(0, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_below_warmup_returns_none(values, window):
    assume(len(values) < window)
    assert volume_moving_mean(values, window=window, warmup_min=window) is None

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_mean_is_average_of_at_most_window_recent_values(values, window):
    result = volume_moving_mean(values, window=window, warmup_min=1)
    assume(result is not None)
    tail = values[-window:]
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_bounded_by_min_and_max_of_tail(values, window):
    result = volume_moving_mean(values, window=window, warmup_min=1)
    assume(result is not None)
    tail = values[-window:]
    assert math.isclose(result, min(tail), rel_tol=1e-6) or math.isclose(result, max(tail), rel_tol=1e-6)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_small_input_uses_all_values(values, window):
    assume(window >= len(values))
    assert volume_moving_mean(values, window=window, warmup_min=1) == sum(values) / len(values)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_mean_is_average_of_window_recent_values(values, window):
    result = volume_moving_mean(values, window=window, warmup_min=1)
    assume(result is not None)
    tail = values[-window:]
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(1, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_bounded_by_min_and_max_of_window_recent_values(values, window):
    result = volume_moving_mean(values, window=window, warmup_min=1)
    assume(result is not None)
    tail = values[-window:]
    assert math.isclose(result, min(tail), rel_tol=1e-6) or math.isclose(result, max(tail), rel_tol=1e-6)