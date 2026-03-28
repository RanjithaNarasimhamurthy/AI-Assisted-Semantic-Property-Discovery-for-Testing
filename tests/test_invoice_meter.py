import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from invoice_meter import invoice_meter

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_counter_increments_by_one(counts, key, prior_value):
    result = invoice_meter(counts, key)
    assert result == prior_value + 1

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x >= 0))
def test_no_cap_always_increments(counts, key, prior_value, max_value):
    assume(max_value is None)
    result = invoice_meter(counts, key, max_value=max_value)
    assert result == prior_value + 1

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_never_exceeds_cap(counts, key, prior_value, max_value):
    assume(max_value is not None)
    result = invoice_meter(counts, key, max_value=max_value)
    assert result <= max_value

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0))
def test_value_stored_in_dict(counts, key, prior_value):
    result = invoice_meter(counts, key)
    assert counts[key] == result

@given(st.integers(), st.text(), st.integers().filter(lambda x: x >= 0), st.integers().filter(lambda x: x > 0))
def test_result_clamped_at_cap_boundary(counts, key, prior_value, max_value):
    assume(max_value is not None)
    result = invoice_meter(counts, key, max_value=max_value)
    if prior_value == max_value:
        assert result == max_value
    else:
        assert result <= max_value

def test_invoice_meter_max_value_cap():
    counts = {}
    key = "test_key"
    max_value = 10
    invoice_meter(counts, key, max_value=max_value)
    assert counts[key] == max_value

def test_invoice_meter_max_value_exceeds_cap():
    counts = {}
    key = "test_key"
    max_value = 10
    invoice_meter(counts, key, max_value=max_value)
    with pytest.raises(ValueError):
        invoice_meter(counts, key, max_value=max_value)

def test_invoice_meter_max_value_negative():
    counts = {}
    key = "test_key"
    max_value = -10
    with pytest.raises(ValueError):
        invoice_meter(counts, key, max_value=max_value)