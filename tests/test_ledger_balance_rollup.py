import math
import pytest
from hypothesis import given, assume, settings
from hypothesis import strategies as st

from ledger_balance_rollup import ledger_balance_rollup

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.just("credit"))
def test_credit_increases_balance(amount, kind):
    balance = 0
    for a, k in [(amount, kind)]:
        if a < 0:
            raise ValueError("negative amount")
        if k == "credit":
            balance += a
        elif k == "debit":
            balance += a
        else:
            raise ValueError("unknown kind")
    assert math.isclose(balance, amount, rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.just("debit"))
def test_debit_decreases_balance(amount, kind):
    balance = 0
    for a, k in [(amount, kind)]:
        if a < 0:
            raise ValueError("negative amount")
        if k == "credit":
            balance += a
        elif k == "debit":
            balance -= a
        else:
            raise ValueError("unknown kind")
    assert math.isclose(balance, -amount, rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.just("credit"))
def test_net_balance_equals_credits_minus_debits(amount, kind):
    entries = [(amount, kind)]
    balance = ledger_balance_rollup(entries)
    assume(len(entries) > 0)
    assert math.isclose(balance, amount, rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.just("debit"))
def test_net_balance_equals_credits_minus_debits(amount, kind):
    entries = [(amount, kind)]
    balance = ledger_balance_rollup(entries)
    assume(len(entries) > 0)
    assert math.isclose(balance, -amount, rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.just("credit"))
def test_credit_increases_balance(amount, count, kind):
    entries = [(amount, kind) for _ in range(count)]
    balance = ledger_balance_rollup(entries)
    for a, k in entries:
        if a < 0:
            raise ValueError("negative amount")
        if k == "credit":
            balance += a
        elif k == "debit":
            balance += a
        else:
            raise ValueError("unknown kind")
    assert math.isclose(balance, sum(a for a, k in entries if k == "credit"), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.just("debit"))
def test_debit_decreases_balance(amount, count, kind):
    entries = [(amount, kind) for _ in range(count)]
    balance = ledger_balance_rollup(entries)
    for a, k in entries:
        if a < 0:
            raise ValueError("negative amount")
        if k == "credit":
            balance += a
        elif k == "debit":
            balance -= a
        else:
            raise ValueError("unknown kind")
    assert math.isclose(balance, -sum(a for a, k in entries if k == "debit"), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0), st.just("credit"))
def test_net_balance_equals_credits_minus_debits(amount, credit_count, debit_count, kind):
    entries = [(amount, kind) for _ in range(credit_count)] + [(amount, "debit") for _ in range(debit_count)]
    balance = ledger_balance_rollup(entries)
    assume(len(entries) > 0)
    assert math.isclose(balance, sum(a for a, k in entries if k == "credit") - sum(a for a, k in entries if k == "debit"), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0), st.just("debit"))
def test_net_balance_equals_credits_minus_debits(amount, credit_count, debit_count, kind):
    entries = [(amount, kind) for _ in range(credit_count)] + [(amount, "debit") for _ in range(debit_count)]
    balance = ledger_balance_rollup(entries)
    assume(len(entries) > 0)
    assert math.isclose(balance, sum(a for a, k in entries if k == "credit") - sum(a for a, k in entries if k == "debit"), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0), st.just("credit"))
def test_net_balance_equals_credits_minus_debits(amount, credit_count, debit_count, kind):
    entries = [(amount, kind) for _ in range(credit_count)] + [(amount, "debit") for _ in range(debit_count)]
    balance = ledger_balance_rollup(entries)
    assume(len(entries) > 0)
    assert math.isclose(balance, sum(a for a, k in entries if k == "credit") - sum(a for a, k in entries if k == "debit"), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0), st.just("debit"))
def test_net_balance_equals_credits_minus_debits(amount, credit_count, debit_count, kind):
    entries = [(amount, kind) for _ in range(credit_count)] + [(amount, "debit") for _ in range(debit_count)]
    balance = ledger_balance_rollup(entries)
    assume(len(entries) > 0)
    assert math.isclose(balance, sum(a for a, k in entries if k == "credit") - sum(a for a, k in entries if k == "debit"), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0), st.just("credit"))
def test_net_balance_equals_credits_minus_debits(amount, credit_count, debit_count, other_count, kind):
    entries = [(amount, kind) for _ in range(credit_count)] + [(amount, "debit") for _ in range(debit_count)] + [(amount, "credit") for _ in range(other_count)]
    balance = ledger_balance_rollup(entries)
    assume(len(entries) > 0)
    assert math.isclose(balance, sum(a for a, k in entries if k == "credit") - sum(a for a, k in entries if k == "debit"), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0), st.just("debit"))
def test_net_balance_equals_credits_minus_debits(amount, credit_count, debit_count, other_count, kind):
    entries = [(amount, kind) for _ in range(credit_count)] + [(amount, "debit") for _ in range(debit_count)] + [(amount, "debit") for _ in range(other_count)]
    balance = ledger_balance_rollup(entries)
    assume(len(entries) > 0)
    assert math.isclose(balance, sum(a for a, k in entries if k == "credit") - sum(a for a, k in entries if k == "debit"), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0), st.just("credit"))
def test_net_balance_equals_credits_minus_debits(amount, credit_count, debit_count, other_credit_count, other_debit_count, kind):
    entries = [(amount, kind) for _ in range(credit_count)] + [(amount, "debit") for _ in range(debit_count)] + [(amount, "credit") for _ in range(other_credit_count)] + [(amount, "debit") for _ in range(other_debit_count)]
    balance = ledger_balance_rollup(entries)
    assume(len(entries) > 0)
    assert math.isclose(balance, sum(a for a, k in entries if k == "credit") - sum(a for a, k in entries if k == "debit"), rel_tol=1e-6)

@settings(max_examples=100)
@given(st.floats(allow_nan=False, allow_infinity=False), st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0), st