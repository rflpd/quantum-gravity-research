# Time-dependent quantum and geometric consistency result

September 30, 2026. Executed successor batch of the
[active quantum goal](holographic_quantum_extension_goal_20260930.md).
The [pre-run protocol](holographic_quench_protocol_20260930.md) specifies
the state, order, independent observables, prediction and rejection gates.

## What was accomplished

For a normalized, evolving one-scalar-particle state in semiclassical AdS3,
three separately implemented integrals satisfy

```text
boundary modular energy = gravitational area response + bulk modular energy.
```

This is a known identity in a controlled model, not a new law or empirical
test. The quantum term equals the first entropy variation, NOT the full
entropy of the non-Gaussian one-particle state. No covariance-only Gaussian
entropy shortcut was used. Geometry and the quantum term are both retained
at order G^0; corrections at higher order in G are not calculated.

The fixed 24-case grid covers two masses, three times, two interval centers
and two radii. All 14 numerical gates pass. Largest relative identity defect
is 5.865e-16; largest quadrature refinement change is 1.244e-14. Independent
boundary primitives and centered hypergeometric controls agree within
8.882e-16. These are numerical checks, not rigorous all-error bounds.

Example: Delta=1.5, alpha=1, t=0, center=0, radius=.1:

```text
boundary = 0.03984102101248777
area     = 0.03517528934874057
bulk     = 0.00466573166374722
```

Omitting the bulk contribution leaves an 11.71% discrepancy in this case.
Omitting it or halving its normalization fails the identity in every grid
case. Independent wave-equation, state normalization, energy, stress,
reflection and dimensional-rescaling checks also pass.

## Prediction challenge

The finite-size coefficient c2 was derived from Taylor coefficients and
half-disk moments before numerical comparison, with no fitted parameters.
See the protocol for its explicit expression and domain. It corrects the
LINEAR bulk modular term, not nonlinear entropy. Nine fixed comparisons
improve by factors 60.56 to 25,230.83 against the leading approximation.
Halving radius reduces the corrected relative remainder by factors
15.842 to 15.988, consistent with the predicted fourth power. All remainder
comparisons are numerically resolved under the frozen protocol.

This extends our checked calculation; novelty is not established. The
underlying integral and centered closed expression are published results.

## Replay failure and diagnosis

The original command `python3 scripts/holographic_quench_control.py --verify`
FAILS and remains unchanged. It compares an in-memory Python report with
JSON-decoded data: six coordinate tuples become lists. Recursive comparison
finds exactly those six type differences, with no value differences.

The separate `scripts/audit_holographic_quench_replay.py` checks frozen
hashes, reruns the calculation and reproduces the complete serialized report
text exactly, without numerical tolerances. Its six gates pass; its own
receipt also replays exactly. Negative unit tests ensure a changed numerical
value, missing field, changed length or NaN cannot be hidden by normalization.
Do not describe the original CLI check as passing.

All 48 selected holographic tests pass. The static quantum report and old
classical completion audit replay exactly. All processes have terminated.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_holographic_quench_replay.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
python3 scripts/holographic_quantum_static.py --verify
python3 scripts/audit_holographic_information_goal.py --verify
```

## Evidence and scope

- Main report: `data/derived/holographic-quantum-quench-v1/report.json`;
  SHA256 `cc15c92fa92f4956e036116ee8868d64e4528f4dabb18291dc5e0e95e692df37`.
- Replay audit: same directory, `replay-audit.json`;
  SHA256 `7c5b8de1df4749167c4fc05dd03918799d80ca0ca6847c032cb2f8b24ddbce9b`.
- Main code SHA256 `f87c15ce3cbef5453e47e917b5cd519900bd038f4f28361276e84de1fe43c31d`.
- Protocol SHA256 `0ef708177801de8d9f078bba76a9da780fae49727c38f61e30a5844ae646d5b6`.
- Five versioned primary-source PDFs, 7,110,810 bytes, with download receipts
  and extracted-text hashes; all five extraction stderr fields are empty.
  Source receipts and environment versions are embedded in the main report.

The state is not a macroscopic black-hole collapse, a homogeneous Vaidya
shell, a full string construction, or evidence for many-worlds. No telescope
data enter this batch. A Page curve and full nonlinear entropy have not been
computed. See [prior art and next gate](holographic_quench_next_20260930.md).
The larger goal remains active; this result alone does not complete it.
