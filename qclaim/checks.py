from __future__ import annotations

import numpy as np

from qclaim import targets
from qclaim.result import Result, Verdict

_STATEVECTOR_QUBIT_LIMIT = 20
_FIDELITY_PASS_THRESHOLD = 1.0 - 1e-6


def _statevector(circuit) -> np.ndarray:
    from qiskit.quantum_info import Statevector

    return np.asarray(Statevector.from_instruction(circuit).data)


def _fidelity(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.abs(np.vdot(a, b)) ** 2)


def check_prepares_state(circuit, target_name: str) -> Result:
    n_qubits = circuit.num_qubits
    claim = f"prepares_state={target_name!r}"

    if n_qubits > _STATEVECTOR_QUBIT_LIMIT:
        return Result(
            verdict=Verdict.UNVERIFIABLE,
            circuit=circuit,
            claim=claim,
            evidence={"n_qubits": n_qubits, "limit": _STATEVECTOR_QUBIT_LIMIT},
            message=(
                f"{n_qubits} qubits > limit {_STATEVECTOR_QUBIT_LIMIT}. "
                "Sampling backend not yet implemented."
            ),
        )

    try:
        target = targets.resolve(target_name, n_qubits=n_qubits)
    except ValueError as exc:
        return Result(
            verdict=Verdict.UNVERIFIABLE,
            circuit=circuit,
            claim=claim,
            evidence={"error": str(exc)},
            message=str(exc),
        )

    produced = _statevector(circuit)

    if produced.shape != target.shape:
        return Result(
            verdict=Verdict.FAIL,
            circuit=circuit,
            claim=claim,
            evidence={
                "produced_dim": produced.shape[0],
                "target_dim": target.shape[0],
                "n_qubits": n_qubits,
            },
            message=(
                f"Dimension mismatch: got {produced.shape[0]}, "
                f"target {target_name!r} has {target.shape[0]}."
            ),
        )

    fidelity = _fidelity(produced, target)
    passed = fidelity >= _FIDELITY_PASS_THRESHOLD
    return Result(
        verdict=Verdict.PASS if passed else Verdict.FAIL,
        circuit=circuit,
        claim=claim,
        evidence={
            "fidelity": fidelity,
            "target": target_name,
            "n_qubits": n_qubits,
            "threshold": _FIDELITY_PASS_THRESHOLD,
        },
        message=f"Fidelity {fidelity:.6f} vs threshold {_FIDELITY_PASS_THRESHOLD:.6f}.",
    )
