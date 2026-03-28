import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from feature_flag_rollout import feature_flag_rollout

@settings(max_examples=100)
@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False))
def test_invalid_percentage_raises(user_id, percentage):
    with pytest.raises(ValueError):
        feature_flag_rollout(user_id, percentage=percentage)

@settings(max_examples=100)
@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False))
def test_result_is_boolean(user_id, percentage):
    result = feature_flag_rollout(user_id, percentage=percentage)
    assert isinstance(result, bool)

@settings(max_examples=100)
@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False))
def test_full_rollout_always_included(user_id, percentage):
    assume(percentage == 1.0)
    assert feature_flag_rollout(user_id, percentage=percentage)

@settings(max_examples=100)
@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False))
def test_zero_rollout_never_included(user_id, percentage):
    assume(percentage == 0.0)
    assert not feature_flag_rollout(user_id, percentage=percentage)

@settings(max_examples=100)
@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False))
def test_bucket_deterministic_per_user(user_id1, user_id2, percentage):
    assume(user_id1 == user_id2)
    assume(0 <= percentage <= 1)
    assert math.isclose(feature_flag_rollout(user_id1, percentage=percentage), feature_flag_rollout(user_id2, percentage=percentage), rel_tol=1e-6)