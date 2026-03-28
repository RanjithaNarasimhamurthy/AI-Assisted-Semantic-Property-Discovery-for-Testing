import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from lr_warmup_schedule import lr_warmup_schedule

@given(st.integers(0, 100), st.floats(allow_nan=False, allow_infinity=False))
def test_non_positive_warmup_raises(warmup_steps, step):
    with pytest.raises(ValueError):
        lr_warmup_schedule(step, warmup_steps=warmup_steps)

@given(st.integers(-100, 0), st.floats(allow_nan=False, allow_infinity=False))
def test_negative_step_raises(step, warmup_steps):
    with pytest.raises(ValueError):
        lr_warmup_schedule(step, warmup_steps=warmup_steps)

@given(st.integers(100, 1000), st.floats(allow_nan=False, allow_infinity=False))
def test_post_warmup_returns_base_lr(step, warmup_steps):
    assume(step >= warmup_steps)
    assert math.isclose(lr_warmup_schedule(step, warmup_steps=warmup_steps), 1e-3, rel_tol=1e-6)

@given(st.integers(0, 99), st.floats(allow_nan=False, allow_infinity=False))
def test_warmup_lr_linearly_scales(step, warmup_steps):
    assume(step < warmup_steps)
    assert math.isclose(lr_warmup_schedule(step, warmup_steps=warmup_steps), 1e-3 * (step / warmup_steps), rel_tol=1e-6)

@given(st.integers(99, 100), st.floats(allow_nan=False, allow_infinity=False))
def test_last_warmup_step_approaches_base_lr(step, warmup_steps):
    assume(step == warmup_steps - 1)
    assert math.isclose(lr_warmup_schedule(step, warmup_steps=warmup_steps), 1e-3 * ((warmup_steps-1)/warmup_steps), rel_tol=1e-6)

@given(st.integers(0, 100), st.floats(allow_nan=False, allow_infinity=False))
def test_result_non_negative(step, warmup_steps):
    assert lr_warmup_schedule(step, warmup_steps=warmup_steps) >= 0