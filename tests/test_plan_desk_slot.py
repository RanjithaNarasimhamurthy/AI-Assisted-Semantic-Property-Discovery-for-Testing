import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from plan_desk_slot import plan_desk_slot

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_invalid_slot_raises_value_error(start, end, existing_start, existing_end):
    with pytest.raises(ValueError):
        plan_desk_slot([(existing_start, existing_end)], (start, end))

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_overlapping_slot_is_rejected(existing_start, existing_end, new_start, new_end):
    assume(new_start < existing_end and new_end > existing_start)
    result, _ = plan_desk_slot([(existing_start, existing_end)], (new_start, new_end))
    assert not result

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_non_overlapping_slot_is_accepted(existing_start, existing_end, new_start, new_end):
    assume(new_start >= existing_end or new_end <= existing_start)
    result, updated = plan_desk_slot([(existing_start, existing_end)], (new_start, new_end))
    assert result
    assert math.isclose(updated[0][0], existing_start, rel_tol=1e-6)
    assert math.isclose(updated[0][1], existing_end, rel_tol=1e-6)
    assert math.isclose(updated[1][0], new_start, rel_tol=1e-6)
    assert math.isclose(updated[1][1], new_end, rel_tol=1e-6)

@given(st.integers(), st.integers(), st.integers(), st.integers(), st.integers(), st.integers())
def test_result_schedule_is_sorted(existing_start, existing_end, new_start, new_end, existing_start2, existing_end2):
    result, updated = plan_desk_slot([(existing_start, existing_end), (existing_start2, existing_end2)], (new_start, new_end))
    assert result
    assert math.isclose(updated[0][0], min(existing_start, existing_start2), rel_tol=1e-6)
    assert math.isclose(updated[0][1], max(existing_end, existing_end2), rel_tol=1e-6)
    assert math.isclose(updated[1][0], new_start, rel_tol=1e-6)
    assert math.isclose(updated[1][1], new_end, rel_tol=1e-6)
    assert math.isclose(updated[2][0], min(existing_start, existing_start2), rel_tol=1e-6)
    assert math.isclose(updated[2][1], max(existing_end, existing_end2), rel_tol=1e-6)

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_adjacent_non_overlapping_slots_accepted(existing_start, existing_end, new_start, new_end):
    assume(new_end == existing_start or new_start == existing_end)
    result, _ = plan_desk_slot([(existing_start, existing_end)], (new_start, new_end))
    assert result

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_per_element_invariant_holds(existing_start, existing_end, new_start, new_end):
    result, updated = plan_desk_slot([(existing_start, existing_end)], (new_start, new_end))
    if result:
        for i in range(len(updated)):
            for j in range(i + 1, len(updated)):
                assert not math.isclose(updated[i][0], updated[j][0], rel_tol=1e-6) or not math.isclose(updated[i][1], updated[j][1], rel_tol=1e-6)
    else:
        for s, e in updated:
            assert not (new_end <= s or new_start >= e)

settings.register_profile(wide, deadline=None)
settings.register_profile(narrow, deadline=500)