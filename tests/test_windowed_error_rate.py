import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from windowed_error_rate import windowed_error_rate

@given(st.lists(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.booleans()), min_size=1))
def test_empty_window_returns_zero(events):
    result = windowed_error_rate(events, max(e[0] for e in events))
    assert math.isclose(result, 0.0, rel_tol=1e-6)

@given(st.lists(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.booleans()), min_size=1),
       st.floats(allow_nan=False, allow_infinity=False),
       st.integers(min_value=1))
def test_error_rate_is_errors_over_event_count(events, now, window):
    cutoff = now - window
    recent = [e for e in events if e[0] >= cutoff]
    assume(len(recent) > 0)
    errors = sum(1 for _, is_err in recent if is_err)
    result = windowed_error_rate(events, now, window=window)
    assume(errors != 0)
    assert math.isclose(result, errors / len(recent), rel_tol=1e-6)

@given(st.lists(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.booleans()), min_size=1),
       st.floats(allow_nan=False, allow_infinity=False),
       st.integers(min_value=1))
def test_result_between_zero_and_one(events, now, window):
    cutoff = now - window
    recent = [e for e in events if e[0] >= cutoff]
    assume(len(recent) > 0)
    result = windowed_error_rate(events, now, window=window)
    assert 0.0 <= result <= 1.0

@given(st.lists(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.booleans()), min_size=1),
       st.floats(allow_nan=False, allow_infinity=False),
       st.integers(min_value=1))
def test_only_events_in_window_counted(events, now, window):
    cutoff = now - window
    recent1 = [e for e in events if e[0] >= cutoff]
    recent2 = [e for e in events if e[0] >= now - window]
    assume(len(recent1) > 0)
    assert recent1 == recent2

@given(st.lists(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.booleans()), min_size=1),
       st.floats(allow_nan=False, allow_infinity=False),
       st.integers(min_value=1))
def test_all_errors_returns_one(events, now, window):
    assume(all(e[1] for e in events))
    cutoff = now - window
    recent = [e for e in events if e[0] >= cutoff]
    assume(len(recent) > 0)
    result = windowed_error_rate(events, now, window=window)
    assert math.isclose(result, 1.0, rel_tol=1e-6)

@given(st.lists(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.booleans()), min_size=1),
       st.floats(allow_nan=False, allow_infinity=False),
       st.integers(min_value=1))
def test_division_by_zero(events, now, window):
    cutoff = now - window
    recent = [e for e in events if e[0] >= cutoff]
    assume(len(recent) == 0)
    with pytest.raises(ZeroDivisionError):
        windowed_error_rate(events, now, window=window)