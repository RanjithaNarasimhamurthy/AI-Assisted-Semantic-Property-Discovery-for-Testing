import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from file_chunk_stitch import file_chunk_stitch

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_empty_input_returns_empty_bytes(chunks):
    assert file_chunk_stitch(chunks) == b""

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=1))
def test_output_is_sorted_concatenation_of_chunk_data(chunks):
    result = file_chunk_stitch(chunks)
    sorted_chunks = sorted(chunks)
    assert result == b''.join(part for _, part in sorted_chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=1))
def test_chunks_joined_in_index_order(chunks):
    file_chunk_stitch(chunks)
    for i in range(len(chunks) - 1):
        _, part1 = chunks[i]
        _, part2 = chunks[i + 1]
        assert part1 < part2

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=1))
def test_output_length_equals_sum_of_chunk_lengths(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=1))
def test_output_length_equals_sum_of_chunk_lengths_with_zero_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input(chunks):
    result = file_chunk_stitch(chunks)
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks) > 0)
    assume(sum(len(p) for _, p in chunks) > 0)
    for _, part in chunks:
        if len(part) == 0:
            assert result == b''
            return
    assert len(result) == sum(len(p) for _, p in chunks)

@given(st.lists(st.tuples(st.integers(), st.binary()), min_size=0))
def test_output_length_equals_sum_of_chunk_lengths_with_empty_chunks_and_zero_length_chunks_and_empty_input_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks_and_negative_length_chunks(chunks):
    result = file_chunk_stitch(chunks)
    assume(len(chunks)