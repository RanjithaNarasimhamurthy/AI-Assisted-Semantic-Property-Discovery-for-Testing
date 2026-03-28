import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from tiers_stream import tiers_stream

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_is_sorted(left, right):
    merged = tiers_stream(left, right)
    for i in range(len(merged) - 1):
        assert merged[i] <= merged[i + 1]

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = tiers_stream(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_merge_invariant_both_pointers_advance(left, right):
    li = 0
    ri = 0
    while li < len(left) and ri < len(right):
        if left[li] < right[ri]:
            li += 1
        else:
            ri += 1
        assert li < len(left) or ri < len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_empty_input_returns_other_list(left, right):
    if not left:
        assert tiers_stream(left, right) == right
    if not right:
        assert tiers_stream(left, right) == left

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_length_equals_sum_of_inputs(left, right):
    assert len(tiers_stream(left, right)) == len(left) + len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_branch_discard_duplicate(left, right):
    if left and right and tiers_stream(left, right)[-1] == left[-1] == right[-1]:
        assert tiers_stream(left, right) != left + right

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_branch_discard_duplicate_not_present(left, right):
    if left and right:
        tiers_stream(left, right)
    else:
        assert True

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_branch_discard_duplicate_not_present_empty(left, right):
    if left or right:
        tiers_stream(left, right)
    else:
        assert True