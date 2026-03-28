import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from maintenance_booking import maintenance_booking

@given(st.integers(), st.integers())
def test_invalid_slot_raises_value_error(start, end):
    with pytest.raises(ValueError):
        maintenance_booking([(start, end)], (start, end))

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_overlapping_slot_is_rejected(start, end, timeline):
    assume(any(not (end <= s or start >= e) for s, e in timeline))
    result, _ = maintenance_booking(timeline, (start, end))
    assert not result

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_non_overlapping_slot_is_accepted(start, end, timeline):
    assume(all(not (end <= s or start >= e) for s, e in timeline))
    result, result_timeline = maintenance_booking(timeline, (start, end))
    assert result
    assert math.isclose(result_timeline, sorted(timeline + [(start, end)]), rel_tol=1e-6)

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_schedule_is_sorted(start, end, timeline):
    result, result_timeline = maintenance_booking(timeline, (start, end))
    assert result
    assert math.isclose(result_timeline, sorted(timeline + [(start, end)]), rel_tol=1e-6)

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_adjacent_non_overlapping_slots_accepted(start, end, timeline):
    assume((end == timeline[0][0] and start != timeline[0][1]) or (start == timeline[-1][1] and end != timeline[-1][0]))
    result, _ = maintenance_booking(timeline, (start, end))
    assert result