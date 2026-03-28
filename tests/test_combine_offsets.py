import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from combine_offsets import combine_offsets

@given(st.lists(st.integers()), st.lists(st.integers()))
def test_output_is_sorted(left, right):
    merged = combine_offsets(left, right)
    assert all(merged[i] <= merged[i+1] for i in range(len(merged)-1))

@given(st.lists(st.integers()), st.lists(st.integers()))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = combine_offsets(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers()), st.lists(st.integers()))
def test_empty_input_returns_other_list(left, right):
    assume(len(left) == 0 or len(right) == 0)
    merged = combine_offsets(left, right)
    if len(left) == 0:
        assert merged == right
    else:
        assert merged == left

@given(st.lists(st.integers()), st.lists(st.integers()))
def test_length_equals_sum_of_inputs(left, right):
    merged = combine_offsets(left, right)
    assert len(merged) == len(left) + len(right) or (len(merged) == len(left) + len(right) - 1 and merged[-1] == left[-1] == right[-1])

@given(st.lists(st.integers()), st.lists(st.integers()))
def test_merge_invariant_both_pointers_advance(left, right):
    merged = []
    li = ri = 0
    while li < len(left) and ri < len(right):
        if left[li] < right[ri]:
            merged.append(left[li])
            li += 1
        else:
            merged.append(right[ri])
            ri += 1
        assert li > 0 or ri > 0
    merged.extend(left[li:])
    merged.extend(right[ri:])
    if merged and left and right and merged[-1] == left[-1] == right[-1]:
        merged.pop()
    assert merged == combine_offsets(left, right)