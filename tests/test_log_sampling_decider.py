import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from log_sampling_decider import log_sampling_decider

@given(st.floats(allow_nan=False, allow_infinity=False))
def test_out_of_range_rate_raises(rate):
    with pytest.raises(ValueError):
        log_sampling_decider("log_id", rate=rate)

@given(st.booleans(), st.floats(allow_nan=False, allow_infinity=False))
def test_result_is_boolean(log_id, rate):
    assert isinstance(log_sampling_decider(log_id, rate=rate), bool)

@given(st.floats(allow_nan=False, allow_infinity=False))
def test_full_rate_always_samples(rate):
    assume(rate == 1.0)
    assert log_sampling_decider("log_id", rate=rate)

@given(st.floats(allow_nan=False, allow_infinity=False))
def test_zero_rate_never_samples(rate):
    assume(rate == 0.0)
    assert not log_sampling_decider("log_id", rate=rate)

@given(st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_sampling_deterministic_for_same_input(log_id, rate):
    assert log_sampling_decider(log_id, rate=rate) == log_sampling_decider(log_id, rate=rate)

@given(st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_sampling_deterministic_for_same_input_different_rate(log_id, rate):
    assert log_sampling_decider(log_id, rate=rate) == log_sampling_decider(log_id, rate=rate + 1.0)

@given(st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_sampling_deterministic_for_same_input_different_log_id(log_id, rate):
    assert log_sampling_decider(log_id, rate=rate) == log_sampling_decider("different_log_id", rate=rate)

@given(st.text(), st.floats(allow_nan=False, allow_infinity=False))
def test_sampling_deterministic_for_same_input_different_log_id_different_rate(log_id, rate):
    assert log_sampling_decider(log_id, rate=rate) == log_sampling_decider("different_log_id", rate=rate + 1.0)