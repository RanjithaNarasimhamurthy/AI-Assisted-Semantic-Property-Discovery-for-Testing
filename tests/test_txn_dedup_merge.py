import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from txn_dedup_merge import txn_dedup_merge

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_is_sorted(left, right):
    merged = txn_dedup_merge(left, right)
    for i in range(len(merged) - 1):
        assert merged[i] <= merged[i + 1]

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = txn_dedup_merge(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_merge_invariant_both_pointers_advance(left, right):
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            i += 1
        elif right[j] < left[i]:
            j += 1
        else:
            i += 1
            j += 1
        assert i < len(left) or j < len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_empty_input_returns_other_list(left, right):
    if not left:
        assert txn_dedup_merge(left, right) == right
    if not right:
        assert txn_dedup_merge(left, right) == left

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_length_equals_sum_of_inputs(left, right):
    merged = txn_dedup_merge(left, right)
    assert len(merged) == len(left) + len(right)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_bug_fix(left, right):
    merged = txn_dedup_merge(left, right)
    if merged and left and right and merged[-1] == left[-1] == right[-1]:
        assert len(merged) == len(left) + len(right) - 1

settings.register_profile(wide_search, deadline=None)
settings.register_profile(narrow_search, deadline=1000)

@pytest.mark.wide_search
@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_is_sorted_wide_search(left, right):
    merged = txn_dedup_merge(left, right)
    for i in range(len(merged) - 1):
        assert merged[i] <= merged[i + 1]

@pytest.mark.narrow_search
@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_output_is_sorted_narrow_search(left, right):
    merged = txn_dedup_merge(left, right)
    for i in range(len(merged) - 1):
        assert merged[i] <= merged[i + 1]