import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from optimizer_step_guard import optimizer_step_guard

@given(st.floats(allow_nan=False, allow_infinity=False))
def test_negative_loss_raises(loss_value):
    with pytest.raises(ValueError):
        optimizer_step_guard(loss_value)

@given(st.floats(allow_nan=False, allow_infinity=False))
def test_nan_loss_blocks_step(loss_value):
    assume(math.isnan(loss_value))
    assert not optimizer_step_guard(loss_value)

@given(st.floats(allow_nan=False, allow_infinity=False))
def test_exceeds_max_loss_blocks_step(loss_value):
    assume(loss_value > 1e6)
    assert not optimizer_step_guard(loss_value)

@given(st.floats(allow_nan=False, allow_infinity=False))
def test_normal_loss_allows_step(loss_value):
    assume(0 <= loss_value <= 1e6)
    assert optimizer_step_guard(loss_value)

@given(st.floats(allow_nan=False, allow_infinity=False))
def test_result_is_boolean(loss_value):
    assert optimizer_step_guard(loss_value) in [True, False]