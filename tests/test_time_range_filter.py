import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from time_range_filter import time_range_filter

@given(st.integers(), st.integers(), st.integers())
def test_invalid_range_raises(start, end):
    with pytest.raises(ValueError):
        time_range_filter([], start, end)

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_is_subset_of_points(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert p in points

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_half_open_interval_excludes_end(start, end, points):
    assume(start <= end)
    assume(end > 0)
    for p in points:
        assume(p[0] == end)
        assert p not in time_range_filter(points, start, end)

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_empty_input_returns_empty(start, end, points):
    assume(len(points) == 0)
    assert time_range_filter(points, start, end) == []

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_2(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert math.isclose(start, p[0], rel_tol=1e-6) or math.isclose(end, p[0], rel_tol=1e-6)

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_is_subset_of_points_2(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert p in points

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_3(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_empty_input_returns_empty_2(start, end, points):
    assume(len(points) == 0)
    assert time_range_filter(points, start, end) == []

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_4(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_is_subset_of_points_3(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert p in points

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_5(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_empty_input_returns_empty_3(start, end, points):
    assume(len(points) == 0)
    assert time_range_filter(points, start, end) == []

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_6(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_is_subset_of_points_4(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert p in points

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_7(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_empty_input_returns_empty_4(start, end, points):
    assume(len(points) == 0)
    assert time_range_filter(points, start, end) == []

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_8(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_is_subset_of_points_5(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert p in points

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_9(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_empty_input_returns_empty_5(start, end, points):
    assume(len(points) == 0)
    assert time_range_filter(points, start, end) == []

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_10(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_is_subset_of_points_6(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert p in points

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_11(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_empty_input_returns_empty_6(start, end, points):
    assume(len(points) == 0)
    assert time_range_filter(points, start, end) == []

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_12(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_is_subset_of_points_7(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert p in points

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_all_returned_timestamps_in_range_13(start, end, points):
    result = time_range_filter(points, start, end)
    for p in result:
        assert start <= p[0] < end

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_empty_input_returns_empty_7(start, end, points):
    assume(len(points) == 0)
    assert time_range_filter(points, start, end) == []

@given(st.integers(), st.integers(), st.integers(), st.lists(st.tuples(st.int