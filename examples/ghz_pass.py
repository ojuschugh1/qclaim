from qiskit import QuantumCircuit

from qclaim import verify


@verify(prepares_state="ghz")
def make_ghz():
    qc = QuantumCircuit(3)
    qc.h(0)
    qc.cx(0, 1)
    qc.cx(1, 2)
    return qc


if __name__ == "__main__":
    result = make_ghz()
    print(f"Verdict:  {result.verdict.value}")
    print(f"Claim:    {result.claim}")
    print(f"Evidence: {result.evidence}")
    print(f"Message:  {result.message}")
