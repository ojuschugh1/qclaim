# qclaim

Runtime verification for AI-generated quantum circuits.

When an LLM or agent writes a Qiskit circuit and says "here's a Bell state",
`qclaim` tells you whether the circuit actually prepares one. Returns `PASS`,
`FAIL`, or `UNVERIFIABLE` with evidence.

## Install

```bash
pip install qclaim
```

Python 3.10+, Qiskit 1.0+.

## Use

```python
from qclaim import verify
from qiskit import QuantumCircuit

@verify(prepares_state="bell")
def make_bell():
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    return qc

result = make_bell()
print(result.verdict)   # PASS
print(result.evidence)  # {'fidelity': 1.0, ...}
```

Broken circuit (LLM forgot the CX):

```python
@verify(prepares_state="bell")
def broken():
    qc = QuantumCircuit(2)
    qc.h(0)
    return qc

result = broken()
print(result.verdict)   # FAIL, fidelity 0.25
```

## Supported claims (v0.1)

- `prepares_state="bell" | "ghz" | "plus" | "minus" | "zero"`

More coming: `unitary_equivalent_to`, `depth_at_most`, `gate_count_at_most`,
`entangles_qubits`, Cirq + PennyLane adapters, CLI. See
[ROADMAP.md](ROADMAP.md).

## Verdicts

- `PASS`: claim verified against ground truth
- `FAIL`: claim contradicted by ground truth
- `UNVERIFIABLE`: circuit too big for exact simulation, or check needs a
  backend that isn't wired up yet

## Background

Song et al. argue in
[Data Verification is the Future of Quantum Computing Copilots](https://arxiv.org/abs/2602.04072)
(AAAI 2026) that LLM hallucinations in quantum code are mathematically
inevitable and verification has to be a foundation, not a filter.
[QUASAR](https://arxiv.org/abs/2510.00967) uses simulator-based checks in RL
training. [QUTest](https://arxiv.org/abs/2605.19736) is the closest prior art
for the assertion API. `qclaim` is the developer-facing library that fits into
existing AI coding workflows.

Full reading list in [CITATIONS.md](CITATIONS.md).

## Related work of mine

- [ClaimCheck](https://github.com/ojuschugh1) - same PASS/FAIL/UNVERIFIABLE
  pattern for classical AI code
- [sqz](https://github.com/ojuschugh1/sqz) - instrumentation library, 290+
  stars, 60 property-based proofs

## License

MIT.
