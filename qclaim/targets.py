from __future__ import annotations

import numpy as np

_INV_SQRT_2 = 1.0 / np.sqrt(2.0)


def bell_state() -> np.ndarray:
    return np.array([_INV_SQRT_2, 0.0, 0.0, _INV_SQRT_2], dtype=complex)


def ghz_state(n_qubits: int = 3) -> np.ndarray:
    dim = 2**n_qubits
    v = np.zeros(dim, dtype=complex)
    v[0] = _INV_SQRT_2
    v[-1] = _INV_SQRT_2
    return v


def plus_state(n_qubits: int = 1) -> np.ndarray:
    dim = 2**n_qubits
    return np.full(dim, 1.0 / np.sqrt(dim), dtype=complex)


def minus_state() -> np.ndarray:
    return np.array([_INV_SQRT_2, -_INV_SQRT_2], dtype=complex)


def zero_state(n_qubits: int = 1) -> np.ndarray:
    dim = 2**n_qubits
    v = np.zeros(dim, dtype=complex)
    v[0] = 1.0
    return v


_REGISTRY = {
    "bell": bell_state,
    "ghz": ghz_state,
    "plus": plus_state,
    "minus": minus_state,
    "zero": zero_state,
}


def resolve(name: str, n_qubits: int | None = None) -> np.ndarray:
    key = name.lower()
    if key not in _REGISTRY:
        raise ValueError(
            f"Unknown target state {name!r}. Known: {sorted(_REGISTRY)}"
        )
    fn = _REGISTRY[key]
    if key in {"ghz", "plus", "zero"}:
        if n_qubits is None:
            raise ValueError(f"Target {name!r} needs n_qubits")
        return fn(n_qubits)
    return fn()
