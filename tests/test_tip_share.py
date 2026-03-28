import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from tip_share import tip_share

@given(st.just(0.0), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0, max_size=10))
def test_empty_ratios_raises_value_error(ratios):
    with pytest.raises(ValueError):
        tip_share(10.0, ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0, max_size=10))
def test_negative_amount_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        tip_share(amount, ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0, max_size=10))
def test_invalid_ratios_raises_value_error(amount, ratios):
    with pytest.raises(ValueError):
        tip_share(amount, ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10))
def test_shares_sum_to_amount_minus_single_fee(amount, ratios):
    result = tip_share(amount, ratios)
    assert math.isclose(sum(result), amount - 0.0, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10))
def test_share_proportional_to_ratio(amount, ratios):
    assume(sum(ratios) != 0)
    result = tip_share(amount, ratios)
    for i in range(len(ratios)):
        assume(ratios[i] != 0)
        assert math.isclose(result[i], (ratios[i] / sum(ratios)) * amount - 0.0, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10))
def test_output_length_equals_ratios_length(amount, ratios):
    result = tip_share(amount, ratios)
    assert len(result) == len(ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1, max_size=10), st.just(0.0))
def test_no_fee_shares_sum_to_amount(amount, ratios, fee):
    result = tip_share(amount, ratios, fee=fee)
    assert math.isclose(sum(result), amount, rel_tol=1e-6)