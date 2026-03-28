import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from audit_window_filter import audit_window_filter

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=0))
@settings(max_examples=1000)
def test_all_returned_timestamps_within_window(timestamps, now, window):
    result = audit_window_filter(timestamps, now, window=window)
    assert all(t > now - window for t in result)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=0))
@settings(max_examples=1000)
def test_boundary_excluded_open_left(timestamps, now, window):
    assume(any(math.isclose(t, now - window, rel_tol=1e-6) for t in timestamps))
    result = audit_window_filter(timestamps, now, window=window)
    assert not any(math.isclose(t, now - window, rel_tol=1e-6) for t in result)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=0))
@settings(max_examples=1000)
def test_result_is_subset_of_input(timestamps, now, window):
    result = audit_window_filter(timestamps, now, window=window)
    assert set(result).issubset(set(timestamps))

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=0))
@settings(max_examples=1000)
def test_ordering_preserved(timestamps, now, window):
    result = audit_window_filter(timestamps, now, window=window)
    assert result == [t for t in timestamps if t in result]

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False)), 
       st.floats(allow_nan=False, allow_infinity=False), 
       st.integers(min_value=0))
@settings(max_examples=1000)
def test_empty_input_returns_empty(timestamps, now, window):
    assume(len(timestamps) == 0)
    result = audit_window_filter(timestamps, now, window=window)
    assert result == []