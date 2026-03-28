import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from latency_rolling_avg import latency_rolling_avg

@pytest.mark.parametrize("window", [-1, 0])
@given(series=st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_nonpositive_window_raises(window, series):
    with pytest.raises(ValueError):
        latency_rolling_avg(series, window=window)

@given(series=st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0))
def test_empty_input_raises(series):
    with pytest.raises(ValueError):
        latency_rolling_avg(series)

@given(series=st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=5))
def test_below_warmup_returns_none(series):
    assume(len(series) < 2)
    assert latency_rolling_avg(series) is None

@given(series=st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=5),
       window=st.integers(1, 10),
       warmup_min=st.integers(1, 10))
def test_mean_is_average_of_at_most_window_recent_values(series, window, warmup_min):
    assume(len(series) >= window)
    tail = series[-window:]
    result = latency_rolling_avg(series, window=window, warmup_min=warmup_min)
    assume(result is not None)
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(series=st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=5),
       window=st.integers(1, 10),
       warmup_min=st.integers(1, 10))
def test_result_bounded_by_min_and_max_of_tail(series, window, warmup_min):
    assume(len(series) >= window)
    tail = series[-window:]
    result = latency_rolling_avg(series, window=window, warmup_min=warmup_min)
    assume(result is not None)
    assert math.isclose(result, min(tail), rel_tol=1e-6)
    assert math.isclose(result, max(tail), rel_tol=1e-6)

@given(series=st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1),
       window=st.integers(1, 10))
def test_small_input_uses_all_values(series, window):
    assume(len(series) <= window)
    assert latency_rolling_avg(series, window=window) == sum(series) / len(series)