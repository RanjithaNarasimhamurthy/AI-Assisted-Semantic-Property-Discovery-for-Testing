import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from job_queue_priority import job_queue_priority

@given(st.integers(allow_nan=False, allow_infinity=False), st.integers(allow_nan=False, allow_infinity=False, min_value=0))
def test_negative_max_jobs_raises(max_jobs, jobs):
    with pytest.raises(ValueError):
        job_queue_priority(jobs, max_jobs=max_jobs)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=1, max_size=100))
def test_full_or_over_capacity_returns_false(max_jobs, jobs):
    assume(len(jobs) >= max_jobs)
    assert not job_queue_priority(jobs, max_jobs=max_jobs)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=0, max_size=99))
def test_under_capacity_returns_true(max_jobs, jobs):
    assume(len(jobs) < max_jobs)
    assert job_queue_priority(jobs, max_jobs=max_jobs)

@given(st.integers(allow_nan=False, allow_infinity=False), st.lists(st.integers(allow_nan=False, allow_infinity=False), min_size=0, max_size=100))
def test_result_is_boolean(max_jobs, jobs):
    assert isinstance(job_queue_priority(jobs, max_jobs=max_jobs), bool)