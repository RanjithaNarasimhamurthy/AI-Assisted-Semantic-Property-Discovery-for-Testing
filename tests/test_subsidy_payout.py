import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from subsidy_payout import subsidy_payout

@given(st.just(0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_empty_ratios_raises_value_error(amount, ratios, fee):
    with pytest.raises(ValueError):
        subsidy_payout(amount, ratios, fee=fee)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_negative_amount_raises_value_error(amount, ratios, fee):
    with pytest.raises(ValueError):
        subsidy_payout(amount, ratios, fee=fee)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_invalid_ratios_raises_value_error(amount, ratios, fee):
    with pytest.raises(ValueError):
        subsidy_payout(amount, ratios, fee=fee)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_shares_sum_to_amount_minus_single_fee(amount, ratios, fee):
    result = subsidy_payout(amount, ratios, fee=fee)
    assume(sum(ratios) > 0)
    assert math.isclose(sum(result), amount - fee, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_share_proportional_to_ratio(amount, ratios, fee):
    result = subsidy_payout(amount, ratios, fee=fee)
    assume(sum(ratios) > 0)
    for i in range(len(ratios)):
        assert math.isclose(result[i], (ratios[i] / sum(ratios)) * amount - fee, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_output_length_equals_ratios_length(amount, ratios, fee):
    result = subsidy_payout(amount, ratios, fee=fee)
    assert len(result) == len(ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.just(0.0))
def test_no_fee_shares_sum_to_amount(amount, ratios, fee):
    result = subsidy_payout(amount, ratios, fee=fee)
    assume(sum(ratios) > 0)
    assert math.isclose(sum(result), amount, rel_tol=1e-6)