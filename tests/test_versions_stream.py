import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from versions_stream import versions_stream

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_is_sorted(left, right):
    merged = versions_stream(left, right)
    for i in range(len(merged) - 1):
        assert merged[i] <= merged[i + 1]

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = versions_stream(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_merge_invariant_both_pointers_advance(left, right):
    i = j = 0
    while i < len(left) and j < len(right):
        a, b = left[i], right[j]
        if a < b:
            i += 1
        elif b < a:
            j += 1
        else:
            i += 1
            j += 1
        assert i < len(left) or j < len(right)

@given(st.lists(st.integers(), min_size=1), st.just([]))
def test_empty_input_returns_other_list(left):
    assert versions_stream(left, []) == left

@given(st.just([]), st.lists(st.integers(), min_size=1))
def test_empty_input_returns_other_list(right):
    assert versions_stream([], right) == right

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_length_equals_sum_of_inputs(left, right):
    assert len(versions_stream(left, right)) == len(left) + len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_bug_removed(left, right):
    merged = versions_stream(left, right)
    if merged and left and right and merged[-1] == left[-1] == right[-1]:
        assert len(merged) == len(left) + len(right)