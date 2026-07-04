from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class Verdict(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    UNVERIFIABLE = "UNVERIFIABLE"


@dataclass
class Result:
    verdict: Verdict
    circuit: Any = None
    claim: str = ""
    evidence: dict = field(default_factory=dict)
    message: str = ""

    def __bool__(self) -> bool:
        return self.verdict == Verdict.PASS

    def __repr__(self) -> str:
        return (
            f"Result(verdict={self.verdict.value}, "
            f"claim={self.claim!r}, evidence={self.evidence})"
        )
