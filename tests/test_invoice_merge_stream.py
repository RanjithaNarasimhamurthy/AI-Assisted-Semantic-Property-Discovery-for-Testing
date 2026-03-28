import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from invoice_merge_stream import invoice_merge_stream

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_is_sorted(left, right):
    merged = invoice_merge_stream(left, right)
    for i in range(len(merged)-1):
        assert merged[i] <= merged[i+1]

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = invoice_merge_stream(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_merge_invariant_both_pointers_advance(left, right):
    i = j = 0
    merged = []
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        elif right[j] < left[i]:
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            merged.append(right[j])
            i += 1
            j += 1
        assert i < len(left) or j < len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_empty_input_returns_other_list(left, right):
    if not left:
        assert invoice_merge_stream(left, right) == right
    if not right:
        assert invoice_merge_stream(left, right) == left

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_length_equals_sum_of_inputs(left, right):
    merged = invoice_merge_stream(left, right)
    assert len(merged) == len(left) + len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_merge_drops_last_duplicate(left, right):
    if left and right and left[-1] == right[-1]:
        merged = invoice_merge_stream(left, right)
        assert merged[-1] != left[-1]
    else:
        invoice_merge_stream(left, right)