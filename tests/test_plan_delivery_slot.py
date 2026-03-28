import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from plan_delivery_slot import plan_delivery_slot

@given(st.integers(), st.integers())
def test_invalid_slot_raises_value_error(start, end):
    with pytest.raises(ValueError):
        plan_delivery_slot([(0, 1)], (start, end))

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_overlapping_slot_is_rejected(start, end, timeline):
    assume(any(not (end <= s or start >= e) for s, e in timeline))
    result, _ = plan_delivery_slot(timeline, (start, end))
    assert not result

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_non_overlapping_slot_is_accepted(start, end, timeline):
    result, _ = plan_delivery_slot(timeline, (start, end))
    assert result

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_schedule_is_sorted(start, end, timeline):
    result, _ = plan_delivery_slot(timeline, (start, end))
    assert math.isclose(result[1], sorted(timeline + [(start, end)]), rel_tol=1e-6)

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_adjacent_non_overlapping_slots_accepted(start, end, timeline):
    assume(any((end == s or start == e) for s, e in timeline))
    result, _ = plan_delivery_slot(timeline, (start, end))
    assert result