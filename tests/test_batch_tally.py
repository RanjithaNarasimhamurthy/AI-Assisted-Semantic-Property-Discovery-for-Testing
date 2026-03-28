import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from batch_tally import batch_tally

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers())
@settings(max_examples=1000)
def test_counter_increments_by_one(counts, key, increment):
    prior_value = counts.get(key, 0)
    result = batch_tally(counts, key)
    assert result == prior_value + 1

@given(st.dictionaries(st.text(), st.integers()), st.text())
@settings(max_examples=1000)
def test_no_cap_always_increments(counts, key):
    prior_value = counts.get(key, 0)
    result = batch_tally(counts, key)
    assert result == prior_value + 1

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers(min_value=1))
@settings(max_examples=1000)
def test_result_never_exceeds_cap(counts, key, max_value):
    assume(counts.get(key, 0) + 1 > max_value)
    result = batch_tally(counts, key, max_value=max_value)
    assert result <= max_value

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers())
@settings(max_examples=1000)
def test_value_stored_in_dict(counts, key, max_value):
    result = batch_tally(counts, key, max_value=max_value)
    assert counts[key] == result

@given(st.dictionaries(st.text(), st.integers()), st.text(), st.integers(min_value=1))
@settings(max_examples=1000)
def test_result_clamped_at_cap_boundary(counts, key, max_value):
    assume(counts.get(key, 0) == max_value)
    result = batch_tally(counts, key, max_value=max_value)
    assert result == max_value