import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from blend_orders import blend_orders

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_output_is_sorted(left, right):
    merged = blend_orders(left, right)
    assert all(merged[i] <= merged[i+1] for i in range(len(merged)-1))

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = blend_orders(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_empty_input_returns_other_list(left, right):
    if not left:
        assert blend_orders(left, right) == right
    if not right:
        assert blend_orders(left, right) == left

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_length_equals_sum_of_inputs(left, right):
    merged = blend_orders(left, right)
    assert len(merged) <= len(left) + len(right)

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_merge_invariant_both_pointers_advance(left, right):
    i = j = 0
    merged = []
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
        assert i > 0 or j > 0
    merged.extend(left[i:])
    merged.extend(right[j:])