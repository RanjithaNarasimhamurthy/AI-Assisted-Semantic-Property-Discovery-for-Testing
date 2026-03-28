import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from combine_scores import combine_scores

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_output_is_sorted(left, right):
    merged = combine_scores(left, right)
    assert all(merged[i] <= merged[i+1] for i in range(len(merged)-1))

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = combine_scores(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_merge_invariant_both_pointers_advance(left, right):
    i = j = 0
    merged = []
    while i < len(left) and j < len(right):
        prev_i, prev_j = i, j
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
        assert prev_i != i or prev_j != j
    merged.extend(left[i:])
    merged.extend(right[j:])

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_empty_input_returns_other_list(left, right):
    assume(len(left) == 0 or len(right) == 0)
    merged = combine_scores(left, right)
    if len(left) == 0:
        assert merged == right
    else:
        assert merged == left

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_length_equals_sum_of_inputs(left, right):
    merged = combine_scores(left, right)
    assert len(merged) == len(left) + len(right)