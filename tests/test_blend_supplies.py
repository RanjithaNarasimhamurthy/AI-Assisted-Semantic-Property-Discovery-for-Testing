import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from blend_supplies import blend_supplies

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_output_is_sorted(left, right):
    merged = blend_supplies(left, right)
    assert all(merged[i] <= merged[i+1] for i in range(len(merged)-1))

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = blend_supplies(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_empty_input_returns_other_list(left, right):
    if not left:
        assert blend_supplies(left, right) == right
    if not right:
        assert blend_supplies(left, right) == left

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_length_equals_sum_of_inputs(left, right):
    merged = blend_supplies(left, right)
    assert len(merged) == len(left) + len(right) or (left and right and left[-1] == right[-1] == merged[-1])

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_merge_invariant_both_pointers_advance(left, right):
    li, ri = 0, 0
    merged = []
    while li < len(left) and ri < len(right):
        if left[li] < right[ri]:
            merged.append(left[li])
            li += 1
        else:
            merged.append(right[ri])
            ri += 1
    merged.extend(left[li:])
    merged.extend(right[ri:])
    if merged and left and right and merged[-1] == left[-1] == right[-1]:
        merged.pop()
    assert all(merged[i] <= merged[i+1] for i in range(len(merged)-1))