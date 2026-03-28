import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st
from shard_assignment import shard_assignment

@given(st.integers(1, 100), st.lists(st.integers(), min_size=1))
def test_non_positive_shards_raises(keys, shards):
    with pytest.raises(ValueError):
        shard_assignment(keys, shards=shards)

@given(st.integers(1, 100), st.lists(st.integers()))
def test_output_has_exactly_shards_buckets(shards, keys):
    buckets = shard_assignment(keys, shards=shards)
    assert len(buckets) == shards

@given(st.integers(1, 100), st.lists(st.integers(), min_size=1))
def test_every_key_assigned_to_exactly_one_bucket(shards, keys):
    buckets = shard_assignment(keys, shards=shards)
    assert sum(len(b) for b in buckets) == len(keys)

@given(st.integers(1, 100), st.lists(st.integers(), min_size=1), st.integers(1, 100))
def test_assignment_deterministic(shards, keys, key):
    buckets1 = shard_assignment(keys, shards=shards)
    buckets2 = shard_assignment(keys, shards=shards)
    idx1 = hash(key) % shards
    idx2 = hash(key) % shards
    assert buckets1[idx1] == buckets2[idx2]

@given(st.integers(1, 100), st.lists(st.integers()))
def test_empty_keys_returns_empty_buckets(shards):
    assume(len(st.lists(st.integers())) == 0)
    buckets = shard_assignment([], shards=shards)
    assert all(len(b) == 0 for b in buckets)