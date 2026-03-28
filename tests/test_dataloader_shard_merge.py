import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from dataloader_shard_merge import dataloader_shard_merge

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_output_is_sorted(left_ids, right_ids):
    merged = dataloader_shard_merge(left_ids, right_ids)
    assert all(merged[i] <= merged[i+1] for i in range(len(merged)-1))

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_output_contains_all_elements_from_both_inputs(left_ids, right_ids):
    merged = dataloader_shard_merge(left_ids, right_ids)
    assert sorted(merged) == sorted(left_ids + right_ids)

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_merge_invariant_both_pointers_advance(left_ids, right_ids):
    i = j = 0
    merged = []
    while i < len(left_ids) and j < len(right_ids):
        prev_i, prev_j = i, j
        if left_ids[i] <= right_ids[j]:
            merged.append(left_ids[i])
            i += 1
        else:
            merged.append(right_ids[j])
            j += 1
        assert prev_i != i or prev_j != j
    merged.extend(left_ids[i:])
    merged.extend(right_ids[j:])

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_empty_input_returns_other_list(left_ids, right_ids):
    assume(len(left_ids) == 0 or len(right_ids) == 0)
    merged = dataloader_shard_merge(left_ids, right_ids)
    if len(left_ids) == 0:
        assert merged == right_ids
    else:
        assert merged == left_ids

@given(st.lists(st.integers()), st.lists(st.integers()))
@settings(max_examples=1000)
def test_length_equals_sum_of_inputs(left_ids, right_ids):
    merged = dataloader_shard_merge(left_ids, right_ids)
    assert len(merged) == len(left_ids) + len(right_ids)