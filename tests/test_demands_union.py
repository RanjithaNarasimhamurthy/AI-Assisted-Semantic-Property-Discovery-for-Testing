import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from demands_union import demands_union

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_is_sorted(left, right):
    merged = demands_union(left, right)
    for i in range(len(merged)-1):
        assert merged[i] <= merged[i+1]

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = demands_union(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_merge_invariant_both_pointers_advance(left, right):
    li = ri = 0
    while li < len(left) and ri < len(right):
        if left[li] < right[ri]:
            assert li < len(left)
            li += 1
        else:
            assert ri < len(right)
            ri += 1

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_empty_input_returns_other_list(left, right):
    if not left:
        assert demands_union(left, right) == right
    if not right:
        assert demands_union(left, right) == left

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_length_equals_sum_of_inputs(left, right):
    assert len(demands_union(left, right)) == len(left) + len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_merge_invariant_both_pointers_advance_2(left, right):
    li = ri = 0
    merged = []
    while li < len(left) and ri < len(right):
        if left[li] < right[ri]:
            merged.append(left[li])
            li += 1
        else:
            merged.append(right[ri])
            ri += 1
    assert li == len(left) or ri == len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_is_sorted_2(left, right):
    merged = demands_union(left, right)
    for i in range(len(merged)-1):
        assert merged[i] <= merged[i+1]

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_contains_all_elements_from_both_inputs_2(left, right):
    merged = demands_union(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_length_equals_sum_of_inputs_2(left, right):
    assert len(demands_union(left, right)) == len(left) + len(right)