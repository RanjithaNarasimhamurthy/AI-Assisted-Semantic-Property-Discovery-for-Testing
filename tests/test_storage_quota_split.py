import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from storage_quota_split import storage_quota_split

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_empty_ratios_raises_value_error(total, ratios, fee):
    with pytest.raises(ValueError):
        storage_quota_split(total, ratios, fee=fee)

@given(st.floats(allow_nan=False, allow_infinity=False), st.just([]), st.floats(allow_nan=False, allow_infinity=False))
def test_negative_amount_raises_value_error(total, ratios, fee):
    with pytest.raises(ValueError):
        storage_quota_split(total, ratios, fee=fee)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_invalid_ratios_raises_value_error(total, ratios, fee):
    with pytest.raises(ValueError):
        storage_quota_split(total, ratios, fee=fee)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_shares_sum_to_amount_minus_single_fee(total, ratios, fee):
    result = storage_quota_split(total, ratios, fee=fee)
    assume(sum(ratios) > 0)
    assert math.isclose(sum(result), total - fee, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_share_proportional_to_ratio(total, ratios, fee):
    result = storage_quota_split(total, ratios, fee=fee)
    assume(sum(ratios) > 0)
    for i in range(len(ratios)):
        assume(ratios[i] > 0)
        assert math.isclose(result[i], (ratios[i] / sum(ratios)) * total - fee, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False))
def test_output_length_equals_ratios_length(total, ratios, fee):
    result = storage_quota_split(total, ratios, fee=fee)
    assert len(result) == len(ratios)

@given(st.floats(allow_nan=False, allow_infinity=False), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.just(0.0))
def test_no_fee_shares_sum_to_amount(total, ratios, fee):
    result = storage_quota_split(total, ratios, fee=fee)
    assume(sum(ratios) > 0)
    assert math.isclose(sum(result), total, rel_tol=1e-6)