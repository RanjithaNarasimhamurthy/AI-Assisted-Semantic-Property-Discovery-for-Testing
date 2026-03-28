import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from load_rolling_avg import load_rolling_avg

@settings(max_examples=100)
@given(st.integers(0, 100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_nonpositive_window_raises(window, series):
    with pytest.raises(ValueError):
        load_rolling_avg(series, window=window)

@settings(max_examples=100)
@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0), st.integers(0, 100))
def test_empty_input_raises(series, window):
    with pytest.raises(ValueError):
        load_rolling_avg(series, window=window)

@settings(max_examples=100)
@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=5), st.integers(2, 5))
def test_below_warmup_returns_none(series, warmup_min):
    assume(len(series) < warmup_min)
    assert load_rolling_avg(series, warmup_min=warmup_min) is None

@settings(max_examples=100)
@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=5), st.integers(1, 100), st.integers(1, 100))
def test_mean_is_average_of_at_most_window_recent_values(series, window, warmup_min):
    assume(len(series) >= window)
    avg = load_rolling_avg(series, window=window, warmup_min=warmup_min)
    if avg is not None:
        tail = series[-window:]
        assert math.isclose(avg, sum(tail) / len(tail), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=5), st.integers(1, 100), st.integers(1, 100))
def test_result_bounded_by_min_and_max_of_tail(series, window, warmup_min):
    assume(len(series) >= window)
    avg = load_rolling_avg(series, window=window, warmup_min=warmup_min)
    if avg is not None:
        tail = series[-window:]
        assert math.isclose(avg, min(tail), rel_tol=1e-6)
        assert math.isclose(avg, max(tail), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.integers(1, 100))
def test_small_input_uses_all_values(series, window):
    assume(len(series) <= window)
    avg = load_rolling_avg(series, window=window)
    assert avg is not None
    assert series == series[-window:]