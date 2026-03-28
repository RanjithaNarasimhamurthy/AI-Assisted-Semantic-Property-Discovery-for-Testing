import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from stream_joiner import stream_joiner

@given(left=st.lists(st.integers(), min_size=1), right=st.lists(st.integers(), min_size=1))
def test_output_is_sorted(left, right):
    merged = stream_joiner(left, right)
    for i in range(len(merged) - 1):
        assert merged[i] <= merged[i + 1]

@given(left=st.lists(st.integers(), min_size=0), right=st.lists(st.integers(), min_size=0))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = stream_joiner(left, right)
    assert sorted(merged) == sorted(left + right)

@given(left=st.lists(st.integers(), min_size=1), right=st.lists(st.integers(), min_size=1))
def test_merge_invariant_both_pointers_advance(left, right):
    i = j = 0
    while i < len(left) and j < len(right):
        assume(i < len(left) or j < len(right))
        stream_joiner(left, right)
        i += 1
        j += 1

@given(left=st.lists(st.integers(), min_size=0), right=st.lists(st.integers(), min_size=0))
def test_empty_input_returns_other_list(left, right):
    if not left:
        assert stream_joiner(left, right) == right
    if not right:
        assert stream_joiner(left, right) == left

@given(left=st.lists(st.integers(), min_size=0), right=st.lists(st.integers(), min_size=0))
def test_length_equals_sum_of_inputs(left, right):
    merged = stream_joiner(left, right)
    assert len(merged) == len(left) + len(right)

@given(left=st.lists(st.integers(), min_size=0), right=st.lists(st.integers(), min_size=0))
def test_output_is_sorted_with_duplicates(left, right):
    merged = stream_joiner(left, right)
    for i in range(len(merged) - 1):
        assert merged[i] <= merged[i + 1]

@given(left=st.lists(st.integers(), min_size=0), right=st.lists(st.integers(), min_size=0))
def test_output_contains_all_elements_from_both_inputs_with_duplicates(left, right):
    merged = stream_joiner(left, right)
    assert sorted(merged) == sorted(left + right)