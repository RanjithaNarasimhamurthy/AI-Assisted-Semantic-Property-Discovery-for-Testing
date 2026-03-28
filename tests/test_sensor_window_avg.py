import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from sensor_window_avg import sensor_window_avg

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1))
def test_nonpositive_window_raises(window, min_samples):
    with pytest.raises(ValueError):
        sensor_window_avg([], window=window, min_samples=min_samples)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.integers(allow_nan=False, allow_infinity=False)))
def test_empty_input_raises(window, min_samples, samples):
    with pytest.raises(ValueError):
        sensor_window_avg(samples, window=window, min_samples=min_samples)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=3))
def test_below_warmup_returns_none(window, min_samples, samples):
    assume(len(samples) < min_samples)
    assert sensor_window_avg(samples, window=window, min_samples=min_samples) is None

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=3))
def test_mean_is_average_of_at_most_window_recent_values(window, min_samples, samples):
    assume(len(samples) >= window)
    result = sensor_window_avg(samples, window=window, min_samples=min_samples)
    assume(result is not None)
    tail = samples[-window:]
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=3))
def test_result_bounded_by_min_and_max_of_tail(window, min_samples, samples):
    assume(len(samples) >= window)
    result = sensor_window_avg(samples, window=window, min_samples=min_samples)
    assume(result is not None)
    tail = samples[-window:]
    assert math.isclose(result, min(tail), rel_tol=1e-6)
    assert math.isclose(result, max(tail), rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=3))
def test_small_input_uses_all_values(window, min_samples, samples):
    assume(len(samples) <= window)
    result = sensor_window_avg(samples, window=window, min_samples=min_samples)
    assume(result is not None)
    assert result == sum(samples) / len(samples)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=3))
def test_non_empty_input_returns_value(window, min_samples, samples):
    result = sensor_window_avg(samples, window=window, min_samples=min_samples)
    assume(result is not None)
    assert result >= 0

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=3))
def test_non_empty_input_returns_value(window, min_samples, samples):
    result = sensor_window_avg(samples, window=window, min_samples=min_samples)
    assume(result is not None)
    assert result <= max(samples)