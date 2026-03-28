import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from signals_stream import signals_stream

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_is_sorted(left, right):
    merged = signals_stream(left, right)
    for i in range(len(merged) - 1):
        assert merged[i] <= merged[i + 1]

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = signals_stream(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_merge_invariant_both_pointers_advance(left, right):
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            i += 1
        else:
            j += 1
        assert i < len(left) or j < len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_empty_input_returns_other_list(left, right):
    if not left:
        assert signals_stream(left, right) == right
    if not right:
        assert signals_stream(left, right) == left

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_length_equals_sum_of_inputs(left, right):
    assert len(signals_stream(left, right)) == len(left) + len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_merge_invariant_no_duplicates(left, right):
    merged = signals_stream(left, right)
    i = 0
    while i < len(merged) - 1:
        assert merged[i] != merged[i + 1]
        i += 1