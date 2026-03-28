import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from gradient_clip_budget import gradient_clip_budget

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_non_positive_max_norm_raises(gradients):
    with pytest.raises(ValueError):
        gradient_clip_budget(gradients, max_norm=0)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=0), st.floats(allow_nan=False, allow_infinity=False, min_value=0))
def test_empty_gradients_returns_empty(gradients, max_norm):
    assert gradient_clip_budget(gradients, max_norm=max_norm) == []

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False, min_value=0))
def test_small_norm_unchanged(gradients, max_norm):
    assume(max_norm >= max(g * g for g in gradients) ** 0.5)
    assert gradient_clip_budget(gradients, max_norm=max_norm) == gradients

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.floats(allow_nan=False, allow_infinity=False, min_value=0))
def test_clipped_norm_equals_max_norm(gradients, max_norm):
    assume(max_norm < max(g * g for g in gradients) ** 0.5)
    clipped_gradients = gradient_clip_budget(gradients, max_norm=max_norm)
    assert math.isclose(max(g * g for g in clipped_gradients) ** 0.5, max_norm, rel_tol=1e-6)

@given(st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1), st.lists(st.floats(allow_nan=False, allow_infinity=False), min_size=1))
def test_direction_preserved_after_clipping(gradients, scaling_factors):
    assume(any(g != 0 for g in gradients))
    assume(any(g != 0 for g in scaling_factors))
    clipped_gradients = [g * scaling_factors[i] for i, g in enumerate(gradients)]
    for i, g in enumerate(gradients):
        for j, g_j in enumerate(gradients):
            if g_j != 0:
                assert math.isclose(clipped_gradients[i] / clipped_gradients[j], gradients[i] / gradients[j], rel_tol=1e-6)