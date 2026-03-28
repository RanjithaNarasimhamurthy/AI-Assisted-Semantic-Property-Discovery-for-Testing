import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from grant_share import grant_share

@given(st.just(0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0, max_size=10))
def test_empty_ratios_raises_value_error(ratios):
    with pytest.raises(ValueError):
        grant_share(10, ratios)

@given(st.integers(min_value=-100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10))
def test_negative_amount_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        grant_share(amount, ratios)

@given(st.integers(min_value=-100), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10))
def test_invalid_ratios_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        grant_share(amount, ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10), st.floats(allow_nan=False, allow_infinity=False))
def test_shares_sum_to_amount_minus_single_fee(amount, ratios, fee):
    result = grant_share(amount, ratios, fee=fee)
    assume(sum(ratios) > 0)
    assert math.isclose(sum(result), amount - fee, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10))
def test_share_proportional_to_ratio(amount, ratios):
    result = grant_share(amount, ratios)
    assume(sum(ratios) > 0)
    for i, r in enumerate(ratios):
        assume(r > 0)
        assert math.isclose(result[i], (r / sum(ratios)) * amount - result[0], rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10))
def test_output_length_equals_ratios_length(amount, ratios):
    result = grant_share(amount, ratios)
    assert len(result) == len(ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10), st.just(0.0))
def test_no_fee_shares_sum_to_amount(amount, ratios, fee):
    result = grant_share(amount, ratios, fee=fee)
    assume(sum(ratios) > 0)
    assert math.isclose(sum(result), amount, rel_tol=1e-6)