import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from rolling_retries import rolling_retries

@given(st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=1))
def test_nonpositive_window_raises(values, window, warmup_min):
    with pytest.raises(ValueError):
        rolling_retries(values, window=window, warmup_min=warmup_min)

@given(st.integers(min_value=0), st.integers(min_value=1))
def test_empty_input_raises(values, warmup_min):
    with pytest.raises(ValueError):
        rolling_retries([])

@given(st.integers(min_value=0), st.integers(min_value=1), st.integers(min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_below_warmup_returns_none(values, window, warmup_min, tail):
    assume(len(tail) < warmup_min)
    assert rolling_retries(values + tail, window=window, warmup_min=warmup_min) is None

@given(st.integers(min_value=0), st.integers(min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_mean_is_average_of_at_most_window_recent_values(values, window, tail):
    result = rolling_retries(values + tail, window=window)
    assume(result is not None)
    assume(len(tail) <= window)
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(min_value=0), st.integers(min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_bounded_by_min_and_max_of_tail(values, window, tail):
    result = rolling_retries(values + tail, window=window)
    assume(result is not None)
    assert math.isclose(result, min(tail), rel_tol=1e-6) or math.isclose(result, max(tail), rel_tol=1e-6)

@given(st.integers(min_value=0), st.integers(min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_small_input_uses_all_values(values, window, tail):
    assume(len(values) <= window)
    assert rolling_retries(values + tail, window=window) == sum(tail) / len(tail)

@given(st.integers(min_value=0), st.integers(min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_mean_is_average_of_all_values(values, window, tail):
    assume(len(values) >= window)
    result = rolling_retries(values + tail, window=window)
    assume(result is not None)
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(min_value=0), st.integers(min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_bounded_by_min_and_max_of_all_values(values, window, tail):
    assume(len(values) >= window)
    result = rolling_retries(values + tail, window=window)
    assume(result is not None)
    assert math.isclose(result, min(values + tail), rel_tol=1e-6) or math.isclose(result, max(values + tail), rel_tol=1e-6)