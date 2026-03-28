import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from backlog_rolling_avg import backlog_rolling_avg

@given(st.integers(min_value=0, max_value=0), st.lists(st.floats(allow_nan=False, allow_infinity=False)))
def test_nonpositive_window_raises(window, values):
    with pytest.raises(ValueError):
        backlog_rolling_avg(values, window=window)

@given(st.just([]))
def test_empty_input_raises(values):
    with pytest.raises(ValueError):
        backlog_rolling_avg(values)

@given(st.integers(min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.integers(min_value=1))
def test_below_warmup_returns_none(window, values, warmup_min):
    assume(len(values) < warmup_min)
    result = backlog_rolling_avg(values, window=window, warmup_min=warmup_min)
    assert result is None

@given(st.integers(min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.integers(min_value=1))
def test_mean_is_average_of_at_most_window_recent_values(window, values, warmup_min):
    assume(len(values) >= warmup_min)
    result = backlog_rolling_avg(values, window=window, warmup_min=warmup_min)
    tail = values[-window:]
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)

@given(st.integers(min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.integers(min_value=1))
def test_result_bounded_by_min_and_max_of_tail(window, values, warmup_min):
    assume(len(values) >= warmup_min)
    result = backlog_rolling_avg(values, window=window, warmup_min=warmup_min)
    tail = values[-window:]
    assert min(tail) <= result <= max(tail)

@given(st.integers(min_value=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.integers(min_value=1))
def test_small_input_uses_all_values(window, values, warmup_min):
    assume(window >= len(values))
    result = backlog_rolling_avg(values, window=window, warmup_min=warmup_min)
    tail = values
    assert math.isclose(result, sum(tail) / len(tail), rel_tol=1e-6)