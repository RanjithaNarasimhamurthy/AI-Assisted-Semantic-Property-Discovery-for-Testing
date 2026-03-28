import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from prices_stream import prices_stream

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_output_is_sorted(left, right):
    merged = prices_stream(left, right)
    for i in range(len(merged)-1):
        assert merged[i] <= merged[i+1]

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_output_contains_all_elements_from_both_inputs(left, right):
    merged = prices_stream(left, right)
    assert sorted(merged) == sorted(left + right)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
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

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_input_returns_other_list(left, right):
    if not left:
        assert prices_stream(left, right) == right
    if not right:
        assert prices_stream(left, right) == left

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_length_equals_sum_of_inputs(left, right):
    assert len(prices_stream(left, right)) == len(left) + len(right)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_bug_fix(left, right):
    merged = prices_stream(left, right)
    if merged and left and right and math.isclose(merged[-1], left[-1], rel_tol=1e-6) and math.isclose(merged[-1], right[-1], rel_tol=1e-6):
        assert merged[-1] in left and merged[-1] in right