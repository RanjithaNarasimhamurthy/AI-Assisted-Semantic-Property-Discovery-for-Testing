import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from royalty_payout import royalty_payout

@given(st.just([]), st.floats(allow_nan=False, allow_infinity=False))
def test_empty_ratios_raises_value_error(ratios, amount):
    with pytest.raises(ValueError):
        royalty_payout(amount, ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.just([]))
def test_negative_amount_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        royalty_payout(amount, ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_invalid_ratios_raises_value_error(amount, ratios):
    total_ratio = sum(ratios)
    assume(total_ratio <= 0)
    with pytest.raises(ValueError):
        royalty_payout(amount, ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_shares_sum_to_amount_minus_single_fee(amount, ratios):
    result = royalty_payout(amount, ratios)
    assert math.isclose(sum(result), amount - 0.0, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_share_proportional_to_ratio(amount, ratios):
    result = royalty_payout(amount, ratios)
    for i, r in enumerate(ratios):
        assume(r != 0)
        assert math.isclose(result[i], (r / sum(ratios)) * amount - 0.0, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_output_length_equals_ratios_length(amount, ratios):
    result = royalty_payout(amount, ratios)
    assert len(result) == len(ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.just(0.0))
def test_no_fee_shares_sum_to_amount(amount, ratios, fee):
    result = royalty_payout(amount, ratios, fee=fee)
    assert math.isclose(sum(result), amount, rel_tol=1e-6)