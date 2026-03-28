import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from credits_allocator import credits_allocator

@given(st.integers(min_value=-100, max_value=0), st.lists(st.integers(min_value=1, max_value=100), min_size=1, max_size=10), st.integers(min_value=0, max_value=100))
def test_negative_total_raises(total, weights, minimum):
    with pytest.raises(ValueError):
        credits_allocator(total, weights, minimum=minimum)

@given(st.integers(min_value=0, max_value=100), st.one_of(st.lists(st.integers(min_value=0, max_value=0), min_size=1, max_size=10), st.just([])), st.integers(min_value=0, max_value=100))
def test_empty_or_zero_weights_raises(total, weights, minimum):
    with pytest.raises(ValueError):
        credits_allocator(total, weights, minimum=minimum)

@given(st.integers(min_value=0, max_value=100), st.lists(st.integers(min_value=1, max_value=100), min_size=1, max_size=10), st.integers(min_value=-100, max_value=-1))
def test_negative_minimum_raises(total, weights, minimum):
    with pytest.raises(ValueError):
        credits_allocator(total, weights, minimum=minimum)

@given(st.integers(min_value=0, max_value=100), st.lists(st.integers(min_value=1, max_value=100), min_size=1, max_size=10), st.integers(min_value=0, max_value=100))
def test_output_length_equals_weights_length(total, weights, minimum):
    result = credits_allocator(total, weights, minimum=minimum)
    assert len(result) == len(weights)

@given(st.integers(min_value=0, max_value=100), st.lists(st.integers(min_value=1, max_value=100), min_size=1, max_size=10), st.integers(min_value=0, max_value=100))
def test_each_allocation_at_least_minimum(total, weights, minimum):
    result = credits_allocator(total, weights, minimum=minimum)
    assert all(alloc >= minimum for alloc in result)

@given(st.integers(min_value=1, max_value=100), st.lists(st.integers(min_value=1, max_value=100), min_size=2, max_size=10), st.integers(min_value=0, max_value=100))
@settings(max_examples=1000)
def test_allocations_proportional_to_weights(total, weights, minimum):
    assume(sum(weights) > 0)
    result = credits_allocator(total, weights, minimum=minimum)
    planned = [max(minimum, (w / sum(weights)) * total) for w in weights]
    for i in range(len(weights)):
        for j in range(i+1, len(weights)):
            if planned[j] > 0:
                assert math.isclose(result[i] / result[j], planned[i] / planned[j], rel_tol=1e-6)

@given(st.just(0), st.lists(st.integers(min_value=1, max_value=100), min_size=1, max_size=10), st.integers(min_value=0, max_value=100))
def test_zero_total_gives_all_minimum(total, weights, minimum):
    result = credits_allocator(total, weights, minimum=minimum)
    assert all(alloc == minimum for alloc in result)