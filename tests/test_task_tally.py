import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from task_tally import task_tally

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_counter_increments_by_one(counts, key, prior_value):
    result = task_tally(counts, key)
    assert result == prior_value + 1

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x >= 0))
def test_no_cap_always_increments(counts, key, prior_value, max_value):
    assume(max_value is None)
    result = task_tally(counts, key, max_value=max_value)
    assert result == prior_value + 1

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_never_exceeds_cap(counts, key, prior_value, max_value):
    assume(max_value is not None and prior_value + 1 > max_value)
    result = task_tally(counts, key, max_value=max_value)
    assert result <= max_value

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_value_stored_in_dict(counts, key, prior_value):
    result = task_tally(counts, key)
    assert counts[key] == result

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_clamped_at_cap_boundary(counts, key, prior_value, max_value):
    assume(max_value is not None and prior_value + 1 == max_value)
    result = task_tally(counts, key, max_value=max_value)
    assert result == max_value

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_clamped_at_cap(counts, key, prior_value, max_value):
    assume(max_value is not None and prior_value + 1 > max_value)
    result = task_tally(counts, key, max_value=max_value)
    assert math.isclose(result, max_value, rel_tol=1e-6)

def test_task_tally_fails_with_negative_max_value():
    with pytest.raises(ValueError):
        task_tally({}, 'key', max_value=-1)

def test_task_tally_fails_with_non_integer_max_value():
    with pytest.raises(TypeError):
        task_tally({}, 'key', max_value=1.5)