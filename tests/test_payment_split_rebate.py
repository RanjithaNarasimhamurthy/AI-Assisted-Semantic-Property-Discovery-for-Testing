import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from payment_split_rebate import payment_split_rebate

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_empty_ratios_raises_value_error(total, ratios, rebate):
    with pytest.raises(ValueError):
        payment_split_rebate(total, ratios, rebate=rebate)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_negative_amount_raises_value_error(total, ratios, rebate):
    with pytest.raises(ValueError):
        payment_split_rebate(total, ratios, rebate=rebate)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_invalid_ratios_raises_value_error(total, ratios, rebate):
    with pytest.raises(ValueError):
        payment_split_rebate(total, ratios, rebate=rebate)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_shares_sum_to_amount_minus_single_fee(total, ratios, rebate):
    result = payment_split_rebate(total, ratios, rebate=rebate)
    assume(sum(ratios) > 0)
    assert math.isclose(sum(result), total - rebate, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_share_proportional_to_ratio(total, ratios, rebate):
    result = payment_split_rebate(total, ratios, rebate=rebate)
    assume(sum(ratios) > 0)
    for i in range(len(ratios)):
        assert math.isclose(result[i], (ratios[i] / sum(ratios)) * total - rebate, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_output_length_equals_ratios_length(total, ratios, rebate):
    result = payment_split_rebate(total, ratios, rebate=rebate)
    assert len(result) == len(ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_no_fee_shares_sum_to_amount(total, ratios, rebate):
    assume(rebate == 0.0)
    result = payment_split_rebate(total, ratios, rebate=rebate)
    assert math.isclose(sum(result), total, rel_tol=1e-6)