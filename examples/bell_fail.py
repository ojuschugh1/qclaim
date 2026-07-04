from qiskit import QuantumCircuit

from qclaim import verify


@verify(prepares_state="bell")
def broken_bell():
    # CX missing. Output is |+0>, not Bell.
    qc = QuantumCircuit(2)
    qc.h(0)
    return qc


if __name__ == "__main__":
    result = broken_bell()
    print(f"Verdict:  {result.verdict.value}")
    print(f"Claim:    {result.claim}")
    print(f"Evidence: {result.evidence}")
    print(f"Message:  {result.message}")
