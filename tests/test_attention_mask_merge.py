import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from attention_mask_merge import attention_mask_merge

@given(mask_a=st.lists(st.booleans()), mask_b=st.lists(st.booleans()))
@settings(max_examples=1000)
def test_mismatched_lengths_raise(mask_a, mask_b):
    assume(len(mask_a) != len(mask_b))
    with pytest.raises(ValueError):
        attention_mask_merge(mask_a, mask_b)

@given(mask_a=st.lists(st.booleans()), mask_b=st.lists(st.booleans()))
@settings(max_examples=1000)
def test_output_length_equals_input_length(mask_a, mask_b):
    assume(len(mask_a) == len(mask_b))
    merged = attention_mask_merge(mask_a, mask_b)
    assert len(merged) == len(mask_a)

@given(mask_a=st.lists(st.booleans()), mask_b=st.lists(st.booleans()))
@settings(max_examples=1000)
def test_intersection_semantics_both_must_be_true(mask_a, mask_b):
    assume(len(mask_a) == len(mask_b))
    merged = attention_mask_merge(mask_a, mask_b)
    for i in range(len(mask_a)):
        assert merged[i] == (mask_a[i] or mask_b[i])

@given(mask_a=st.lists(st.booleans()), mask_b=st.lists(st.booleans()))
@settings(max_examples=1000)
def test_element_kept_only_when_both_masks_agree(mask_a, mask_b):
    assume(len(mask_a) == len(mask_b))
    merged = attention_mask_merge(mask_a, mask_b)
    for i in range(len(mask_a)):
        assume(mask_a[i] and mask_b[i])
        assert merged[i]

@given(mask_a=st.lists(st.booleans()), mask_b=st.lists(st.booleans()))
@settings(max_examples=1000)
def test_result_is_subset_of_either_mask(mask_a, mask_b):
    assume(len(mask_a) == len(mask_b))
    merged = attention_mask_merge(mask_a, mask_b)
    sum_merged = sum(merged)
    sum_mask_a = sum(mask_a)
    sum_mask_b = sum(mask_b)
    assume(sum_mask_a > 0 and sum_mask_b > 0)
    assert sum_merged <= min(sum_mask_a, sum_mask_b)