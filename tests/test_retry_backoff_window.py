import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from retry_backoff_window import retry_backoff_window

@given(attempts=st.integers(min_value=0))
def test_negative_attempts_raises(attempts):
    with pytest.raises(ValueError):
        retry_backoff_window(attempts - 1)

@given(attempts=st.integers(min_value=0), base=st.floats(allow_nan=False, allow_infinity=False), max_delay=st.floats(allow_nan=False, allow_infinity=False))
def test_delay_is_exponential_before_cap(attempts, base, max_delay):
    delay = retry_backoff_window(attempts, base=base, max_delay=max_delay)
    assert math.isclose(delay, base * (2 ** attempts), rel_tol=1e-6)

@given(attempts=st.integers(min_value=0), base=st.floats(allow_nan=False, allow_infinity=False), max_delay=st.floats(allow_nan=False, allow_infinity=False))
def test_delay_capped_at_max_delay(attempts, base, max_delay):
    delay = retry_backoff_window(attempts, base=base, max_delay=max_delay)
    assume(delay > max_delay)
    assert math.isclose(delay, max_delay, rel_tol=1e-6)

@given(attempts=st.integers(min_value=0), base=st.floats(allow_nan=False, allow_infinity=False), max_delay=st.floats(allow_nan=False, allow_infinity=False))
def test_uncapped_delay_returned_as_is(attempts, base, max_delay):
    delay = retry_backoff_window(attempts, base=base, max_delay=max_delay)
    assume(delay <= max_delay)
    assert math.isclose(delay, base * (2 ** attempts), rel_tol=1e-6)

@given(attempts1=st.integers(min_value=0), attempts2=st.integers(min_value=0))
def test_result_non_decreasing_with_attempts(attempts1, attempts2):
    assume(attempts2 >= attempts1)
    delay1 = retry_backoff_window(attempts1)
    delay2 = retry_backoff_window(attempts2)
    assert math.isclose(delay1, delay2, rel_tol=1e-6) or delay2 >= delay1