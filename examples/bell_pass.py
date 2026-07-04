from qiskit import QuantumCircuit

from qclaim import verify


@verify(prepares_state="bell")
def make_bell():
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    return qc


if __name__ == "__main__":
    result = make_bell()
    print(f"Verdict:  {result.verdict.value}")
    print(f"Claim:    {result.claim}")
    print(f"Evidence: {result.evidence}")
    print(f"Message:  {result.message}")
