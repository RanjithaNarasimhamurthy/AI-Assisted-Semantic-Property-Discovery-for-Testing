import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from timestamps_stream import timestamps_stream

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_output_is_sorted(left, right):
    merged = timestamps_stream(left, right)
    for i in range(len(merged)-1):
        assert merged[i] <= merged[i+1]

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = timestamps_stream(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_merge_invariant_both_pointers_advance(left, right):
    i = j = 0
    while i < len(left) and j < len(right):
        timestamps_stream(left, right)
        assume(i < len(left) or j < len(right))
        if left[i] <= right[j]:
            i += 1
        else:
            j += 1

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_input_returns_other_list(left, right):
    assume(len(left) == 0 or len(right) == 0)
    merged = timestamps_stream(left, right)
    assert merged == list(left if len(right) == 0 else right)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_length_equals_sum_of_inputs(left, right):
    merged = timestamps_stream(left, right)
    assert len(merged) == len(left) + len(right)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_drops_duplicates(left, right):
    assume(len(left) > 0 and len(right) > 0 and left[-1] == right[-1])
    merged = timestamps_stream(left, right)
    assert merged[-1] != left[-1]

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_drops_duplicates_from_right(left, right):
    assume(len(left) > 0 and len(right) > 0 and left[-1] == right[-1])
    merged = timestamps_stream(left, right)
    assert merged[-1] != right[-1]

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_drops_duplicates_from_left(left, right):
    assume(len(left) > 0 and len(right) > 0 and left[-1] == right[-1])
    merged = timestamps_stream(left, right)
    assert merged[-1] != left[-1]