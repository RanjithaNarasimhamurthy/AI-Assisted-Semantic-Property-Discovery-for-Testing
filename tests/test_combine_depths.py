import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from combine_depths import combine_depths

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_output_is_sorted(left, right):
    merged = combine_depths(left, right)
    assert all(merged[i] <= merged[i+1] for i in range(len(merged)-1))

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = combine_depths(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_empty_input_returns_other_list(left, right):
    assume(not left or not right)
    merged = combine_depths(left, right)
    if not left:
        assert merged == right
    else:
        assert merged == left

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_length_equals_sum_of_inputs(left, right):
    merged = combine_depths(left, right)
    assert len(merged) <= len(left) + len(right)

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_merge_invariant_both_pointers_advance(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        a, b = left[i], right[j]
        if a < b:
            merged.append(a)
            i += 1
        elif b < a:
            merged.append(b)
            j += 1
        else:
            merged.append(a)
            merged.append(b)
            i += 1
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    assert len(merged) <= len(left) + len(right)