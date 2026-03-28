import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from reservation_overlap_check import reservation_overlap_check

@given(st.integers(), st.integers())
def test_invalid_candidate_raises(c_start, c_end):
    with pytest.raises(ValueError):
        reservation_overlap_check([(1, 2)], (c_start, c_end))

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_non_overlapping_returns_false(c_start, c_end, reservations):
    assume(c_start < c_end)
    for start, end in reservations:
        assume(c_end <= start or c_start >= end)
    assert not reservation_overlap_check(reservations, (c_start, c_end))

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_overlapping_returns_true(c_start, c_end, reservations):
    assume(not (c_end <= min(s for s, e in reservations) or c_start >= max(e for s, e in reservations)))
    assert reservation_overlap_check(reservations, (c_start, c_end))

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_is_boolean(c_start, c_end, reservations):
    result = reservation_overlap_check(reservations, (c_start, c_end))
    assert result in [True, False]

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_touching_endpoints_do_not_overlap(c_start, c_end, reservations):
    assume(c_end == min(s for s, e in reservations) or c_start == max(e for s, e in reservations))
    assume(not (c_end <= min(s for s, e in reservations) or c_start >= max(e for s, e in reservations)))
    assert not reservation_overlap_check(reservations, (c_start, c_end))