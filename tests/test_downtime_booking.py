import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from downtime_booking import downtime_booking

@given(st.integers(), st.integers())
def test_invalid_slot_raises_value_error(start, end):
    with pytest.raises(ValueError):
        downtime_booking([], [start, end])

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_overlapping_slot_is_rejected(existing, start, end):
    candidate = [start, end]
    assume(any(overlaps(slot, candidate) for slot in existing))
    result, _ = downtime_booking(existing, candidate)
    assert not result

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_non_overlapping_slot_is_accepted(existing, start, end):
    candidate = [start, end]
    assume(not any(overlaps(slot, candidate) for slot in existing))
    result, merged = downtime_booking(existing, candidate)
    assert result
    assert math.isclose(merged[0][0], min(slot[0] for slot in existing + [candidate]))
    assert math.isclose(merged[-1][1], max(slot[1] for slot in existing + [candidate]))

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_result_schedule_is_sorted(existing, start, end):
    candidate = [start, end]
    result, merged = downtime_booking(existing, candidate)
    assert result
    assert all(merged[i][1] > merged[i+1][0] for i in range(len(merged)-1))

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_adjacent_non_overlapping_slots_accepted(existing, start, end):
    candidate = [start, end]
    assume(end == existing[0][0] or start == existing[-1][1])
    result, _ = downtime_booking(existing, candidate)
    assert result
    assert not any(overlaps(candidate, slot) for slot in existing)

@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_per_element_invariant_holds(existing, start, end):
    candidate = [start, end]
    result, merged = downtime_booking(existing, candidate)
    if result:
        assert all(merged[i][1] > merged[i+1][0] for i in range(len(merged)-1))
    else:
        assert all(overlaps(slot, candidate) for slot in existing)

@settings(max_examples=100)
@given(st.integers(), st.integers(), st.lists(st.tuples(st.integers(), st.integers())))
def test_per_element_invariant_holds_over_time(existing, start, end):
    candidate = [start, end]
    for _ in range(100):
        result, merged = downtime_booking(existing, candidate)
        if result:
            assert all(merged[i][1] > merged[i+1][0] for i in range(len(merged)-1))
        else:
            assert all(overlaps(slot, candidate) for slot in existing)
        existing = merged

def overlaps(a, b):
    return not (b[1] <= a[0] or b[0] >= a[1])