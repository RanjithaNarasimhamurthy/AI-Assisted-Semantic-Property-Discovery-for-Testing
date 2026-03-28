import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from credit_share import credit_share

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(), min_size=0))
def test_empty_ratios_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        credit_share(amount, ratios)

@given(st.floats(max_value=-1, allow_nan=False, allow_infinity=False), st.lists(st.integers(), min_size=1))
def test_negative_amount_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        credit_share(amount, ratios)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(), min_size=1))
def test_invalid_ratios_raises_value_error(amount, ratios):
    assume(sum(ratios) <= 0)
    with pytest.raises(ValueError):
        credit_share(amount, ratios)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_shares_sum_to_amount_minus_single_fee(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = credit_share(amount, ratios, fee=fee)
    assert math.isclose(sum(result), amount - fee * len(ratios), rel_tol=1e-6)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_share_proportional_to_ratio(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = credit_share(amount, ratios, fee=fee)
    for i, r in enumerate(ratios):
        assert math.isclose(result[i], (r / sum(ratios)) * amount - fee, rel_tol=1e-6)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_output_length_equals_ratios_length(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = credit_share(amount, ratios, fee=fee)
    assert len(result) == len(ratios)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(), min_size=1))
def test_no_fee_shares_sum_to_amount(amount, ratios):
    assume(sum(ratios) > 0)
    result = credit_share(amount, ratios, fee=0.0)
    assert math.isclose(sum(result), amount, rel_tol=1e-6)