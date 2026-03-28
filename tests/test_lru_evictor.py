import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from lru_evictor import lru_evictor

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=0))
def test_negative_capacity_raises(capacity, order):
    with pytest.raises(ValueError):
        lru_evictor(order, capacity=capacity)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=0))
def test_evicts_oldest_until_at_capacity(capacity, order):
    if len(order) > capacity:
        lru_evictor(order, capacity=capacity)
        assert len(order) <= capacity
    else:
        assert order == lru_evictor(order, capacity=capacity)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_length_at_most_capacity(capacity, order):
    result = lru_evictor(order, capacity=capacity)
    assert len(result) <= capacity

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=1))
def test_result_is_suffix_of_original_order(capacity, order):
    result = lru_evictor(order, capacity=capacity)
    assert result == order[-len(result):]

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=1))
def test_no_eviction_when_under_capacity(capacity, order):
    if len(order) <= capacity:
        assert order == lru_evictor(order, capacity=capacity)
    else:
        result = lru_evictor(order, capacity=capacity)
        assert len(result) <= capacity
        assert result == order[-len(result):]

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=1))
def test_per_element_invariant(capacity, order):
    if len(order) > capacity:
        result = lru_evictor(order, capacity=capacity)
        for i in range(len(order) - len(result)):
            assert order[i] == result[i]