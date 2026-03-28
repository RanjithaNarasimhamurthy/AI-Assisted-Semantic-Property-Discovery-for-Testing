import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from allocate_bounty_cut import allocate_bounty_cut

@given(st.lists(st.integers(min_value=1), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_empty_ratios_raises_value_error(amount, fee):
    with pytest.raises(ValueError):
        allocate_bounty_cut(amount, [])

@given(st.floats(max_value=-1, allow_nan=False, allow_infinity=False), st.lists(st.integers(min_value=1), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_negative_amount_raises_value_error(amount, ratios, fee):
    with pytest.raises(ValueError):
        allocate_bounty_cut(amount, ratios, fee=fee)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(max_value=0), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_invalid_ratios_raises_value_error(amount, ratios, fee):
    with pytest.raises(ValueError):
        allocate_bounty_cut(amount, ratios, fee=fee)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(min_value=1), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_shares_sum_to_amount_minus_single_fee(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = allocate_bounty_cut(amount, ratios, fee=fee)
    assert math.isclose(sum(result), amount - fee, rel_tol=1e-6)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(min_value=1), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_share_proportional_to_ratio(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = allocate_bounty_cut(amount, ratios, fee=fee)
    for i, r in enumerate(ratios):
        assert math.isclose(result[i], (r / sum(ratios)) * amount - fee, rel_tol=1e-6)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(min_value=1), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_output_length_equals_ratios_length(amount, ratios, fee):
    result = allocate_bounty_cut(amount, ratios, fee=fee)
    assert len(result) == len(ratios)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.integers(min_value=1), min_size=1), st.just(0.0))
def test_no_fee_shares_sum_to_amount(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = allocate_bounty_cut(amount, ratios, fee=fee)
    assert math.isclose(sum(result), amount, rel_tol=1e-6)