from __future__ import annotations

import functools
from typing import Any, Callable

from qclaim import checks
from qclaim.result import Result, Verdict


def verify(*, prepares_state: str | None = None) -> Callable:
    """Wrap a function returning a QuantumCircuit; return a Result on call."""
    if prepares_state is None:
        raise TypeError("verify() needs a claim, e.g. prepares_state='bell'")

    def decorator(fn: Callable[..., Any]) -> Callable[..., Result]:
        @functools.wraps(fn)
        def wrapper(*args, **kwargs) -> Result:
            circuit = fn(*args, **kwargs)
            if circuit is None:
                return Result(
                    verdict=Verdict.UNVERIFIABLE,
                    claim=f"prepares_state={prepares_state!r}",
                    message=f"{fn.__name__} returned None",
                )
            return checks.check_prepares_state(circuit, prepares_state)

        return wrapper

    return decorator
