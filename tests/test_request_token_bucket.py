import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from request_token_bucket import request_token_bucket

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False))
def test_invalid_rate_or_capacity_raises(rate, capacity, tokens, now):
    with pytest.raises(ValueError):
        request_token_bucket(tokens, now, rate=rate, capacity=capacity)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False))
def test_no_tokens_available_denies_request(rate, capacity, tokens, now):
    tokens["available"] = 0
    tokens["last"] = now
    assume(rate > 0 and capacity > 0)
    assert not request_token_bucket(tokens, now, rate=rate, capacity=capacity)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False))
def test_token_consumed_and_last_updated(rate, capacity, tokens, now):
    tokens["available"] = 1
    tokens["last"] = now
    assume(rate > 0 and capacity > 0)
    assert request_token_bucket(tokens, now, rate=rate, capacity=capacity)
    assert tokens["available"] == 0
    assert tokens["last"] == now

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False))
def test_refill_bounded_by_capacity(rate, capacity, tokens, now):
    tokens["available"] = 10
    tokens["last"] = now
    assume(rate > 0 and capacity > 0)
    assert math.isclose(request_token_bucket(tokens, now, rate=rate, capacity=capacity), min(capacity, tokens["available"] + int((now - tokens["last"]) * rate)), rel_tol=1e-6)

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False))
def test_refill_non_decreasing_in_time(rate, capacity, tokens, now1, now2):
    tokens["available"] = 10
    tokens["last"] = now1
    assume(rate > 0 and capacity > 0)
    assert math.isclose(request_token_bucket(tokens, now1, rate=rate, capacity=capacity), request_token_bucket(tokens, now2, rate=rate, capacity=capacity), rel_tol=1e-6) or (request_token_bucket(tokens, now1, rate=rate, capacity=capacity) <= request_token_bucket(tokens, now2, rate=rate, capacity=capacity))