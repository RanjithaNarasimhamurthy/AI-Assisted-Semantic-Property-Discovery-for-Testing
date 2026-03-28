import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from kv_snapshot_reader import kv_snapshot_reader

@given(st.lists(st.tuples(st.integers(), st.integers()), min_size=1))
def test_returns_value_for_matching_key(snapshot):
    key = snapshot[0][0]
    result = kv_snapshot_reader(snapshot, key)
    assert result == snapshot[0][1]

@given(st.lists(st.tuples(st.integers(), st.integers())))
def test_early_exit_on_sorted_miss(snapshot):
    assume(snapshot)
    key = snapshot[0][0]
    for k, v in snapshot:
        assume(k > key)
        assert kv_snapshot_reader(snapshot, key) == snapshot[0][1]

@given(st.lists(st.tuples(st.integers(), st.integers())), st.integers())
def test_missing_key_returns_default(snapshot, default):
    key = snapshot[0][0]
    assume(key not in [k for k, v in snapshot])
    assert kv_snapshot_reader(snapshot, key) == default

@given(st.lists(st.tuples(st.integers(), st.integers())), st.integers())
def test_at_most_one_value_returned(snapshot, default):
    key = snapshot[0][0]
    result = kv_snapshot_reader(snapshot, key)
    assert isinstance(result, (int, float)) or result == default

@given(st.lists(st.tuples(st.integers(), st.integers())))
def test_linear_scan_terminates_at_first_match_or_overshoot(snapshot):
    key = snapshot[0][0]
    for i, (k, v) in enumerate(snapshot):
        if k == key or k > key:
            assert kv_snapshot_reader(snapshot, key) == v
            break
    else:
        assert kv_snapshot_reader(snapshot, key) == snapshot[-1][1]