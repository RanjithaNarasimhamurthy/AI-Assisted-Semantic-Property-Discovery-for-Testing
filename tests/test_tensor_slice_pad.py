import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from tensor_slice_pad import tensor_slice_pad

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_invalid_range_raises(start, end, values, pad):
    with pytest.raises(ValueError):
        tensor_slice_pad(values, start, end, pad=pad)

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_output_length_equals_end_minus_start(start, end, values, pad):
    result = tensor_slice_pad(values, start, end, pad=pad)
    assert len(result) == end - start

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_out_of_bounds_padded_with_pad_value(values, start, end, pad):
    assume(end > len(values))
    result = tensor_slice_pad(values, start, end, pad=pad)
    assert len(result) == end - start
    assert all(x == pad for x in result[start:])

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_in_bounds_slice_no_padding(values, start, end, pad):
    assume(end <= len(values))
    result = tensor_slice_pad(values, start, end, pad=pad)
    assert result == values[start:end]

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_no_extra_padding_when_aligned(values, start, end, pad):
    assume(end - start == len(values[start:end]))
    result = tensor_slice_pad(values, start, end, pad=pad)
    assert result == values[start:end]

@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_no_extra_padding_when_aligned_and_padded(values, start, end, pad):
    assume(end - start > len(values[start:end]))
    result = tensor_slice_pad(values, start, end, pad=pad)
    assert len(result) == end - start
    assert result[:len(values[start:end])] == values[start:end]
    assert all(x == pad for x in result[len(values[start:end]):])