import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from rebate_splitter import rebate_splitter

@given(st.just(0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0, max_size=10))
def test_empty_ratios_raises_value_error(ratios):
    with pytest.raises(ValueError):
        rebate_splitter(10, ratios)

@given(st.integers(min_value=-100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0, max_size=10))
def test_negative_amount_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        rebate_splitter(amount, ratios)

@given(st.integers(min_value=-100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10))
def test_invalid_ratios_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        rebate_splitter(amount, ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10), st.floats(allow_nan=False, allow_infinity=False))
def test_shares_sum_to_amount_minus_single_fee(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = rebate_splitter(amount, ratios, fee=fee)
    assert math.isclose(sum(result), amount - fee, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10), st.floats(allow_nan=False, allow_infinity=False))
def test_share_proportional_to_ratio(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = rebate_splitter(amount, ratios, fee=fee)
    for i, r in enumerate(ratios):
        assume(r > 0)
        assert math.isclose(result[i], (r / sum(ratios)) * amount - fee, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10), st.floats(allow_nan=False, allow_infinity=False))
def test_output_length_equals_ratios_length(amount, ratios, fee):
    result = rebate_splitter(amount, ratios, fee=fee)
    assert len(result) == len(ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10))
def test_no_fee_shares_sum_to_amount(amount, ratios):
    assume(fee == 0.0)
    result = rebate_splitter(amount, ratios)
    assert math.isclose(sum(result), amount, rel_tol=1e-6)