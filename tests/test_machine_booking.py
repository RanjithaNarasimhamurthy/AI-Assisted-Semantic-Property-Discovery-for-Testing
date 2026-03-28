import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from machine_booking import machine_booking

@given(st.integers(), st.integers())
def test_invalid_slot_raises_value_error(start, end):
    with pytest.raises(ValueError):
        machine_booking([(start, end)], (start, end))

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_overlapping_slot_is_rejected(start, end, timeline):
    assume(any(not (end <= s or start >= e) for s, e in timeline))
    result, _ = machine_booking(timeline, (start, end))
    assert not result

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_non_overlapping_slot_is_accepted(start, end, timeline):
    assume(all(not (end <= s or start >= e) for s, e in timeline))
    result, _ = machine_booking(timeline, (start, end))
    assert result

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_schedule_is_sorted(start, end, timeline):
    result, _ = machine_booking(timeline, (start, end))
    assert result
    assert math.isclose(sorted([s[0] for s in timeline + [(start, end)]]), [s[0] for s in result], rel_tol=1e-6)

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_adjacent_non_overlapping_slots_accepted(start, end, timeline):
    assume(all(not (end <= s or start >= e) for s, e in timeline))
    assume(end == timeline[0][0] or start == timeline[-1][1])
    result, _ = machine_booking(timeline, (start, end))
    assert result