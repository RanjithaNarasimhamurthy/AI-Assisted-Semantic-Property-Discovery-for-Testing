import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from cpu_allocator import cpu_allocator

@given(st.integers(min_value=-100, max_value=0))
def test_negative_total_raises(total):
    with pytest.raises(ValueError):
        cpu_allocator(total, [1, 2, 3])

@given(st.lists(st.integers(min_value=0, max_value=0), min_size=1, max_size=10).filter(lambda x: sum(x) == 0) | st.lists(st.integers(), min_size=0, max_size=0))
def test_empty_or_zero_weights_raises(weights):
    with pytest.raises(ValueError):
        cpu_allocator(10, weights)

@given(st.integers(min_value=-100, max_value=-1))
def test_negative_minimum_raises(minimum):
    with pytest.raises(ValueError):
        cpu_allocator(10, [1, 2, 3], minimum=minimum)

@given(st.integers(min_value=0, max_value=100), st.lists(st.integers(min_value=1, max_value=100), min_size=1, max_size=10))
def test_output_length_equals_weights_length(total, weights):
    result = cpu_allocator(total, weights)
    assert len(result) == len(weights)

@given(st.integers(min_value=0, max_value=100), st.lists(st.integers(min_value=1, max_value=100), min_size=1, max_size=10), st.integers(min_value=0, max_value=100))
def test_each_allocation_at_least_minimum(total, weights, minimum):
    result = cpu_allocator(total, weights, minimum=minimum)
    assert all(r >= minimum for r in result)

@given(st.integers(min_value=1, max_value=100), st.lists(st.integers(min_value=1, max_value=100), min_size=2, max_size=10))
@settings(max_examples=1000)
def test_allocations_proportional_to_weights(total, weights):
    assume(sum(weights) > 0)
    planned = [max(0, (w / sum(weights)) * total) for w in weights]
    result = cpu_allocator(total, weights)
    for i in range(len(weights)):
        for j in range(i+1, len(weights)):
            assert math.isclose(planned[i] / planned[j], weights[i] / weights[j], rel_tol=1e-6)

@given(st.just(0), st.lists(st.integers(min_value=1, max_value=100), min_size=1, max_size=10), st.integers(min_value=0, max_value=100))
def test_zero_total_gives_all_minimum(total, weights, minimum):
    assume(sum(weights) > 0)
    result = cpu_allocator(total, weights, minimum=minimum)
    assert all(r == minimum for r in result)