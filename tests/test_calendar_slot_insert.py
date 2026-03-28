import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from calendar_slot_insert import calendar_slot_insert

@given(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False)))
def test_invalid_slot_raises_value_error(slot):
    start, end = slot
    assume(start >= end)
    with pytest.raises(ValueError):
        calendar_slot_insert([], slot)

@given(st.lists(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))), 
       st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False)))
def test_overlapping_slot_is_rejected(existing, slot):
    start, end = slot
    assume(start < end)
    assume(any(not (end <= s or start >= e) for s, e in existing))
    result, schedule = calendar_slot_insert(existing, slot)
    assert not result
    assert schedule == existing

@given(st.lists(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))), 
       st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False)))
def test_non_overlapping_slot_is_accepted(existing, slot):
    start, end = slot
    assume(start < end)
    assume(all(end <= s or start >= e for s, e in existing))
    result, schedule = calendar_slot_insert(existing, slot)
    assert result
    assert schedule == sorted(existing + [slot])

@given(st.lists(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))), 
       st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False)))
def test_result_schedule_is_sorted(existing, slot):
    start, end = slot
    assume(start < end)
    result, schedule = calendar_slot_insert(existing, slot)
    if result:
        assert schedule == sorted(existing + [slot])

@given(st.lists(st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))), 
       st.tuples(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False)))
def test_adjacent_non_overlapping_slots_accepted(existing, slot):
    start, end = slot
    assume(start < end)
    assume(any(end == s or start == e for s, e in existing))
    assume(all(end <= s or start >= e for s, e in existing))
    result, schedule = calendar_slot_insert(existing, slot)
    assert result
    assert schedule == sorted(existing + [slot])