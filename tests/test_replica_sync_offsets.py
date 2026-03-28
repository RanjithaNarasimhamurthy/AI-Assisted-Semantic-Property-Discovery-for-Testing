import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from replica_sync_offsets import replica_sync_offsets

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_result_contains_only_primary_offsets_not_in_replica(primary, replica):
    missing = replica_sync_offsets(primary, replica)
    assert all(o in primary and o not in replica for o in missing)

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_merge_invariant_tracks_both_lists(primary, replica):
    i = j = 0
    missing = []
    while i < len(primary) and j < len(replica):
        if primary[i] < replica[j]:
            missing.append(primary[i])
            i += 1
        elif replica[j] < primary[i]:
            j += 1
        else:
            i += 1
            j += 1
        assert primary[i] < replica[j] or primary[i] == replica[j]
    missing.extend(primary[i:])
    assert primary[i:] == []

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_trailing_primary_offsets_appended(primary, replica):
    missing = replica_sync_offsets(primary, replica)
    assert missing == primary[i:] if i < len(primary) else []

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_result_sorted(primary, replica):
    missing = replica_sync_offsets(primary, replica)
    assert all(missing[i] <= missing[i+1] for i in range(len(missing)-1))

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_identical_inputs_return_empty(primary, replica):
    assert replica_sync_offsets(primary, replica) == []

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_bug_fix(primary, replica):
    missing = replica_sync_offsets(primary, replica)
    if missing and replica and missing[-1] == replica[-1]:
        assert missing[-1] not in primary[i:]
    else:
        assert missing[-1] == replica[-1]

@given(st.lists(st.integers(), min_size=1), st.lists(st.integers(), min_size=1))
def test_bug_fix2(primary, replica):
    missing = replica_sync_offsets(primary, replica)
    if missing and replica and missing[-1] == replica[-1]:
        missing.pop()
        assert missing == primary[i:-1] if i < len(primary) else []
    else:
        assert missing == primary[i:] if i < len(primary) else []

settings.register_profile(wide_search, settings(max_examples=1000))
settings.register_profile(narrow_search, settings(max_examples=100))