import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from batchnorm_running_mean import batchnorm_running_mean

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_out_of_range_momentum_raises(current_mean, batch_mean, momentum):
    assume(momentum < 0 or momentum > 1)
    with pytest.raises(ValueError):
        batchnorm_running_mean(current_mean, batch_mean, momentum=momentum)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.floats(min_value=0, max_value=1, allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_ema_formula_correct(current_mean, batch_mean, momentum):
    result = batchnorm_running_mean(current_mean, batch_mean, momentum=momentum)
    expected = momentum * current_mean + (1 - momentum) * batch_mean
    assert math.isclose(result, expected, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_zero_momentum_ignores_current_mean(current_mean, batch_mean):
    assume(True)
    result = batchnorm_running_mean(current_mean, batch_mean, momentum=0)
    assert math.isclose(result, batch_mean, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_full_momentum_returns_current_mean(current_mean, batch_mean):
    assume(True)
    result = batchnorm_running_mean(current_mean, batch_mean, momentum=1)
    assert math.isclose(result, current_mean, rel_tol=1e-6)

@given(st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False), st.floats(min_value=0, max_value=1, allow_nan=False, allow_infinity=False))
@settings(max_examples=1000)
def test_result_is_weighted_average_of_both_means(current_mean, batch_mean, momentum):
    result = batchnorm_running_mean(current_mean, batch_mean, momentum=momentum)
    assert min(current_mean, batch_mean) <= result <= max(current_mean, batch_mean)