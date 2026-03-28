import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from gpu_memory_pool import gpu_memory_pool

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1))
def test_non_positive_capacity_raises(capacity, request, allocations):
    with pytest.raises(ValueError):
        gpu_memory_pool(allocations, request, capacity=capacity)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1))
def test_negative_request_raises(capacity, request, allocations):
    with pytest.raises(ValueError):
        gpu_memory_pool(allocations, request, capacity=capacity)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.integers(allow_nan=False, allow_infinity=False))
def test_over_capacity_request_denied(capacity, request, allocations):
    assume(request > 0)
    assume(capacity > 0)
    assume(sum(allocations) + request > capacity)
    assert not gpu_memory_pool(allocations, request, capacity=capacity)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.integers(allow_nan=False, allow_infinity=False))
def test_within_capacity_request_granted(capacity, request, allocations):
    assume(request >= 0)
    assume(capacity > 0)
    assume(sum(allocations) + request <= capacity)
    assert gpu_memory_pool(allocations, request, capacity=capacity)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=1), st.integers(allow_nan=False, allow_infinity=False))
def test_exact_capacity_request_denied(capacity, request, allocations):
    assume(request >= 0)
    assume(capacity > 0)
    assume(sum(allocations) + request == capacity)
    assert not gpu_memory_pool(allocations, request, capacity=capacity)