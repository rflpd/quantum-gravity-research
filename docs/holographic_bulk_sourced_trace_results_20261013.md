# Sourced trace action and general endpoint bookkeeping

## Verification

Report: `../data/derived/holographic-bulk-sourced-trace-v1/report.json`.
SHA256: `e07f3199e2049b822b2d3ccc3cd25b9bb1edbd12210448e0f42612f4d6f1fbdb`.
All12 preregistered gates pass. Fresh complete replay matches, and all
eight input hashes match. The final combined15-test sourced suite passes,
including five new trace tests and four tensor-endpoint tests. The latter
include a direct60-digit raw-action finite-part integration for four
independent uniform profiles. No project-wide full-suite claim.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_sourced_trace.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_sourced*.py' -v
```

Protocol: `holographic_bulk_sourced_trace_protocol_20261013.md`.
Uniform supplement protocol: `holographic_bulk_tensor_endpoint_supplement_20261013.md`.
Derivation: `holographic_bulk_sourced_trace_argument_20261013.md`.

## Results

The trace sector matches the independent scalar calculation after keeping
both scalar and gravitational endpoints. The net endpoint has a uniform
divergence exp(-beta*epsilon)/(8pi*epsilon^2), while its trace-minus-uniform
part tends to -p^2/(32pi). The scalar endpoint's nonuniform part vanishes
only at fixed positive wall. Restoring the net endpoint recovers the
previously derived scalar heat/radial finite conversion.

Max errors divided by p^2 where appropriate:

- Endpoint finite-limit error: 1.247e-8.
- Raw conversion error: 1.543e-7.
- Endpoint-restored conversion error: 1.418e-7.
- Green identity and heat/scalar agreement: each2.776e-17.
- Finest scalar endpoint difference: 7.461e-8.
- Heat-prefactor omission control error: 1.481e-7.
- Metric finite-difference error: 1.398e-8; radial integral error6.662e-16.
- Uniform endpoint-moment relative error: 1.222e-14.

The exact-source nonuniform endpoint extension has a reviewed uniform
bound Cp^2. Trace and trace-free results synthesize the general smooth
symmetric-probe endpoint ledger. A crucial distinction is explicit:
the saved heat-to-canonical-STRESS correction combines with the gravity
endpoint Kg, NOT with the net DN endpoint Knet. Using the latter double
counts the finite scalar endpoint Ks. See the argument for all coefficients.

The raw uniform action was also integrated directly at epsilon=1e-10,
60digits, for s^n exp(-3s), n1..4, wall0.04. All four agree with P_FP-Kg
within the prespecified absolute2e-7 tolerance. The n4 profile verifies
zero local correction with a nonzero bulk response.

## Preserved failure and reviews

Initial production computed the report but JSON writing failed on a
NumPy boolean. The partial artifact is retained as
`../data/derived/holographic-bulk-sourced-trace-v1/report.serialization-failed.partial.json`.
Gate values were converted to native bool and JSON is now serialized
before opening the output file. Scientific thresholds were unchanged.
The subsequent production and replay completed successfully.

Goodall (01a13540-6a8c-7970-a91c-486b0958464e) reviewed the trace formulas;
Nash (01a13544-99e1-72a1-8d64-61ebd06943f5) reviewed the tensor extension
and endpoint accounting. Both completed and were closed. All owned
production/replay/test sessions are terminal. These are internal AI reviews.

Next: assemble the common finite-wall weak functional with explicit
preparation/reference terms, and audit its use for the actual published
modular/QES probes. This result is neither a global physical-state
identification nor the full order-G entropy or a unification discovery.
