import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from search_result_pager import search_result_pager

@given(st.integers(min_value=1), st.integers(min_value=1), st.integers(min_value=1))
@settings(max_examples=100)
def test_invalid_page_raises(page, page_size, results):
    with pytest.raises(ValueError):
        search_result_pager(results, page, page_size=page_size)

@given(st.integers(min_value=0), st.integers(min_value=1), st.lists(st.integers()))
@settings(max_examples=100)
def test_non_positive_page_size_raises(page, page_size, results):
    with pytest.raises(ValueError):
        search_result_pager(results, page, page_size=page_size)

@given(st.integers(min_value=1), st.integers(min_value=1, max_value=100), st.lists(st.integers()))
@settings(max_examples=100)
def test_start_index_computed_correctly(page, page_size, results):
    start = search_result_pager(results, page, page_size=page_size)[0]
    assert math.isclose(start, (page - 1) * page_size, rel_tol=1e-6)

@given(st.integers(min_value=1), st.integers(min_value=1, max_value=100), st.lists(st.integers()), st.integers(min_value=1))
@settings(max_examples=100)
def test_result_is_exclusive_slice(page, page_size, results, start_index):
    result = search_result_pager(results, page, page_size=page_size)
    assert result == results[start_index:start_index + page_size]

@given(st.integers(min_value=1), st.integers(min_value=1, max_value=100), st.lists(st.integers()))
@settings(max_examples=100)
def test_out_of_bounds_page_returns_empty(page, page_size, results):
    assume((page - 1) * page_size >= len(results))
    result = search_result_pager(results, page, page_size=page_size)
    assert result == []