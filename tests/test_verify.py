from __future__ import annotations

import numpy as np
import pytest
from qiskit import QuantumCircuit

from qclaim import Verdict, verify
from qclaim.checks import check_prepares_state
from qclaim.targets import bell_state, ghz_state, resolve


def test_bell_state_normalized():
    v = bell_state()
    assert np.isclose(np.vdot(v, v), 1.0)


def test_ghz_state_normalized():
    for n in (2, 3, 5):
        v = ghz_state(n)
        assert np.isclose(np.vdot(v, v), 1.0)


def test_resolve_bell():
    v = resolve("bell")
    expected = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
    assert np.allclose(v, expected)


def test_resolve_unknown_target_raises():
    with pytest.raises(ValueError):
        resolve("not_a_real_state")


def test_resolve_ghz_requires_qubit_count():
    with pytest.raises(ValueError):
        resolve("ghz")


def test_bell_pass():
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    result = check_prepares_state(qc, "bell")
    assert result.verdict == Verdict.PASS
    assert result.evidence["fidelity"] == pytest.approx(1.0)


def test_ghz_pass():
    qc = QuantumCircuit(3)
    qc.h(0)
    qc.cx(0, 1)
    qc.cx(1, 2)
    result = check_prepares_state(qc, "ghz")
    assert result.verdict == Verdict.PASS


def test_bell_missing_cx_fails():
    qc = QuantumCircuit(2)
    qc.h(0)
    result = check_prepares_state(qc, "bell")
    assert result.verdict == Verdict.FAIL
    assert result.evidence["fidelity"] < 1.0


def test_bell_wrong_qubit_count_fails():
    qc = QuantumCircuit(3)
    qc.h(0)
    qc.cx(0, 1)
    result = check_prepares_state(qc, "bell")
    assert result.verdict == Verdict.FAIL
    assert "produced_dim" in result.evidence


def test_too_large_is_unverifiable():
    from qclaim.checks import _STATEVECTOR_QUBIT_LIMIT

    n = _STATEVECTOR_QUBIT_LIMIT + 1
    qc = QuantumCircuit(n)
    qc.h(0)
    result = check_prepares_state(qc, "plus")
    assert result.verdict == Verdict.UNVERIFIABLE


def test_decorator_returns_result():
    @verify(prepares_state="bell")
    def make_bell():
        qc = QuantumCircuit(2)
        qc.h(0)
        qc.cx(0, 1)
        return qc

    result = make_bell()
    assert result.verdict == Verdict.PASS
    assert bool(result) is True


def test_decorator_catches_missing_cx():
    @verify(prepares_state="bell")
    def broken():
        qc = QuantumCircuit(2)
        qc.h(0)
        return qc

    result = broken()
    assert result.verdict == Verdict.FAIL
    assert bool(result) is False


def test_decorator_requires_claim():
    with pytest.raises(TypeError):
        verify()
