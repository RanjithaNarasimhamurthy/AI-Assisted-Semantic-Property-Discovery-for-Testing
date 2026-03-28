import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from reserve_band import reserve_band

@given(st.integers(), st.integers())
def test_invalid_slot_raises_value_error(start, end):
    with pytest.raises(ValueError):
        reserve_band([], [start, end])

@given(st.integers(), st.integers())
def test_overlapping_slot_is_rejected(existing, candidate):
    assume(any(overlaps(slot, candidate) for slot in existing))
    result, _ = reserve_band(existing, candidate)
    assert not result

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_non_overlapping_slot_is_accepted(existing, candidate_start, candidate_end):
    assume(not any(overlaps(slot, [candidate_start, candidate_end]) for slot in existing))
    result, merged = reserve_band(existing, [candidate_start, candidate_end])
    assert result
    assert math.isclose(merged[0][0], min(existing[0][0], candidate_start), rel_tol=1e-6)
    assert math.isclose(merged[-1][1], max(existing[-1][1], candidate_end), rel_tol=1e-6)

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_result_schedule_is_sorted(existing, candidate_start, candidate_end):
    result, merged = reserve_band(existing, [candidate_start, candidate_end])
    assert result
    assert merged == sorted(existing + [[candidate_start, candidate_end]])

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_adjacent_non_overlapping_slots_accepted(existing, candidate_start, candidate_end):
    assume(candidate_end == existing[0][0] or candidate_start == existing[-1][1])
    result, merged = reserve_band(existing, [candidate_start, candidate_end])
    assert result
    assert not any(overlaps(slot, [candidate_start, candidate_end]) for slot in existing)

def overlaps(a, b):
    return not (b[1] <= a[0] or b[0] >= a[1])