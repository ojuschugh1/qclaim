# Roadmap

## v0.1 (now)

- `@verify(prepares_state=...)` decorator
- Statevector-based fidelity check
- Targets: bell, ghz, plus, minus, zero
- Qiskit only

## v0.2

- `unitary_equivalent_to=<circuit>`
- `depth_at_most=<n>`
- `gate_count_at_most={...}`
- Arbitrary target statevectors
- CLI: `qclaim check <path>`

## v0.3

- `entangles_qubits=[...]`
- `measurement_distribution=<dict>` (sampling)
- Cirq adapter
- Docs site

## v0.4

- PennyLane adapter
- LangChain + MCP integration
- Empirical run against QuanBench outputs
- Blog post + arXiv preprint

## v0.5

- Hardware-backed assertion translation (arXiv:2505.03885)
- Bayesian sequential verification for large circuits (arXiv:2605.15601)
