import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from token_expiry_check import token_expiry_check

@given(st.integers(), st.just(None), st.floats(allow_nan=False, allow_infinity=False))
def test_missing_key_returns_none_or_default(key, now, tokens):
    tokens = {k: (1, 1) for k in range(10)}
    result = token_expiry_check(tokens, key, now)
    assert result is None or result == 1

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_expired_entry_returns_none(key, now, tokens):
    tokens = {key: (1, now)}
    assume(now >= tokens[key][1])
    result = token_expiry_check(tokens, key, now)
    assert result is None

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_valid_entry_returns_stored_value(key, now, tokens):
    tokens = {key: (1, now)}
    assume(now < tokens[key][1])
    result = token_expiry_check(tokens, key, now)
    assert math.isclose(result, tokens[key][0])

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_boundary_expiry_treated_as_expired(key, now, tokens):
    tokens = {key: (1, now)}
    assume(math.isclose(now, tokens[key][1]))
    result = token_expiry_check(tokens, key, now)
    assert result is None

@given(st.integers(), st.floats(allow_nan=False, allow_infinity=False), st.floats(allow_nan=False, allow_infinity=False))
def test_result_is_none_or_stored_value(key, now, tokens):
    tokens = {key: (1, now)}
    result = token_expiry_check(tokens, key, now)
    assert result is None or math.isclose(result, tokens[key][0])