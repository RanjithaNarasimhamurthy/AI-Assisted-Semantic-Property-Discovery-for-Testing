import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from inspection_booking import inspection_booking

@given(st.integers(), st.integers())
def test_invalid_slot_raises_value_error(start, end):
    with pytest.raises(ValueError):
        inspection_booking([(0, 1)], (start, end))

@given(st.integers(), st.integers())
def test_overlapping_slot_is_rejected(existing_start, existing_end):
    existing = [(existing_start, existing_end)]
    candidate = (existing_start - 1, existing_end)
    assume(not (candidate[0] >= candidate[1]))
    assume(not (candidate[0] < existing[0][0] and candidate[1] > existing[0][1]))
    assume(not (candidate[0] > existing[0][0] and candidate[1] < existing[0][1]))
    result, _ = inspection_booking(existing, candidate)
    assert not result

@given(st.integers(), st.integers())
def test_non_overlapping_slot_is_accepted(existing_start, existing_end):
    existing = [(existing_start, existing_end)]
    candidate = (existing_start + 1, existing_end + 1)
    assume(not (candidate[0] >= candidate[1]))
    result, merged = inspection_booking(existing, candidate)
    assert result
    assert math.isclose(merged[0][0], existing_start, rel_tol=1e-6)
    assert math.isclose(merged[-1][1], existing_end + 1, rel_tol=1e-6)
    assert all(math.isclose(merged[i][0], merged[i-1][1], rel_tol=1e-6) for i in range(1, len(merged)))

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_result_schedule_is_sorted(existing_start, existing_end, candidate_start, candidate_end):
    existing = [(existing_start, existing_end)]
    candidate = (candidate_start, candidate_end)
    assume(not (candidate[0] >= candidate[1]))
    result, merged = inspection_booking(existing, candidate)
    assert result
    assert math.isclose(merged[0][0], existing_start, rel_tol=1e-6)
    assert math.isclose(merged[-1][1], candidate_end, rel_tol=1e-6)
    assert all(math.isclose(merged[i][0], merged[i-1][1], rel_tol=1e-6) for i in range(1, len(merged)))

@given(st.integers(), st.integers())
def test_adjacent_non_overlapping_slots_accepted(existing_start, existing_end):
    existing = [(existing_start, existing_end)]
    candidate = (existing_end, existing_end + 1)
    assume(not (candidate[0] >= candidate[1]))
    result, _ = inspection_booking(existing, candidate)
    assert result