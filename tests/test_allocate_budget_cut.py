import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from allocate_budget_cut import allocate_budget_cut

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.floats(min_value=0, allow_nan=False, allow_infinity=False), min_size=1))
def test_empty_ratios_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        allocate_budget_cut(amount, [])

@given(st.floats(max_value=-1, allow_nan=False, allow_infinity=False), st.lists(st.floats(min_value=0, allow_nan=False, allow_infinity=False), min_size=1))
def test_negative_amount_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        allocate_budget_cut(amount, ratios)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.floats(max_value=0, allow_nan=False, allow_infinity=False), min_size=1))
def test_invalid_ratios_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        allocate_budget_cut(amount, ratios)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.floats(min_value=0, allow_nan=False, allow_infinity=False), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_shares_sum_to_amount_minus_single_fee(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = allocate_budget_cut(amount, ratios, fee=fee)
    assert math.isclose(sum(result), amount - len(ratios) * fee, rel_tol=1e-6)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.floats(min_value=0, allow_nan=False, allow_infinity=False), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_share_proportional_to_ratio(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = allocate_budget_cut(amount, ratios, fee=fee)
    for i in range(len(ratios)):
        assert math.isclose(result[i], (ratios[i] / sum(ratios)) * amount - fee, rel_tol=1e-6)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.floats(min_value=0, allow_nan=False, allow_infinity=False), min_size=1), st.floats(min_value=0, allow_nan=False, allow_infinity=False))
def test_output_length_equals_ratios_length(amount, ratios, fee):
    assume(sum(ratios) > 0)
    result = allocate_budget_cut(amount, ratios, fee=fee)
    assert len(result) == len(ratios)

@given(st.floats(min_value=0, allow_nan=False, allow_infinity=False), st.lists(st.floats(min_value=0, allow_nan=False, allow_infinity=False), min_size=1))
def test_no_fee_shares_sum_to_amount(amount, ratios):
    assume(sum(ratios) > 0)
    result = allocate_budget_cut(amount, ratios)
    assert math.isclose(sum(result), amount, rel_tol=1e-6)