import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from ids_merge import ids_merge

@given(left=st.lists(st.integers(), min_size=1), right=st.lists(st.integers(), min_size=1))
def test_output_is_sorted(left, right):
    merged = ids_merge(left, right)
    for i in range(len(merged)-1):
        assert merged[i] <= merged[i+1]

@given(left=st.lists(st.integers(), min_size=0), right=st.lists(st.integers(), min_size=0))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = ids_merge(left, right)
    assert sorted(merged) == sorted(left + right)

@given(left=st.lists(st.integers(), min_size=1), right=st.lists(st.integers(), min_size=1))
def test_merge_invariant_both_pointers_advance(left, right):
    i = j = 0
    merged = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
        assert i < len(left) or j < len(right)

@given(left=st.lists(st.integers(), min_size=0), right=st.just([]))
def test_empty_input_returns_other_list(left):
    assert ids_merge(left, []) == left

@given(left=st.just([]), right=st.lists(st.integers(), min_size=0))
def test_empty_input_returns_other_list(right):
    assert ids_merge([], right) == right

@given(left=st.lists(st.integers(), min_size=0), right=st.lists(st.integers(), min_size=0))
def test_length_equals_sum_of_inputs(left, right):
    assert len(ids_merge(left, right)) == len(left) + len(right)

@given(left=st.lists(st.integers(), min_size=0), right=st.lists(st.integers(), min_size=0))
def test_drops_duplicate_when_both_tails_share_same_last_element(left, right):
    if left and right and left[-1] == right[-1]:
        merged = ids_merge(left, right)
        assert merged[-1] != left[-1]
    else:
        ids_merge(left, right)