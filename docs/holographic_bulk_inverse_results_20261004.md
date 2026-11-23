# Euclidean Bulk Inverse Qualification

October 4, 2026. **PROGRESS under the unchanged active goal.** The previous
turn was also progress: it established the canonical particular metric
and horizon controls. This batch goes further by reconstructing the
Euclidean bulk response from the specified complete graviton inverse.

## Main Result

For the regular fastest-falloff Landau TT inverse on Euclidean global
AdS3, and the declared leading-primary scheme with no extra finite
source-metric boundary vertex,

    integral sqrt(g) G2_ab,cd H^cd[FJ] = H_ab[FJ].

Restoring the canonical covariance and half-vertex gives
h_Q=3G H[FJ], and the unit-composite preparation derivative is
h1=-3G H[FJ]/sqrt(2). No coefficient is fitted to the old metric or
replica answer. The [argument](holographic_bulk_inverse_argument_20261004.md)
and [independent review](holographic_bulk_inverse_projector_review_20261004.md)
qualify this Euclidean BULK-ONLY convolution within its stated prescription.
They do not establish every interacting boundary vertex or counterterm.

The key mechanism is a normalizable radial term in the TT projector and
inverse. Although H is pointwise transverse/traceless, it has a logarithmic
norm divergence and requires a boundary-sensitive inverse extension.
The actual kernel has G2_ab,zz/z -> (2/pi)H_ab[u^3], producing a finite
boundary pairing. The earlier two-derivative Green boundary form vanishes;
that is a different expression and does not remove this finite pairing.
The auxiliary scalar term is not a newly discovered particle or force.

The global proof moves the observation point to the center of the compact
hyperbolic ball. Uniform sphere-boundary estimates and the complete
kernel's integrable coincidence singularity control every endpoint.
The isolated scalar contribution is more singular at coincidence and
must NOT be integrated separately while discarding its contact terms.

## Retained Failure and Numerical Checks

The initial literal implementation of the paper's five components failed
its own trace equation. Its finest aligned coefficient error was about
1.05e10. The report retains this branch and its output. From the other
components, the trace relation requires 2x/n in the affected derivative
coefficient; at n=3 this is 2x/3, not the printed 5x/6. The independent
reviewer checked the PDF and algebra. The correction was specified before
rerunning the unchanged coefficient targets and thresholds.

This is a local formula-consistency finding, not a claim of previously
unknown physics, priority, or invalidation of the paper's overall result.

| Observation point (Z,X1,X2) | Final full-kernel relative error | Error when scalar term omitted |
| --- | --- | --- |
| (1,0,0) | 7.80675e-5 | 1.000078 |
| (0.8,0.3,-0.2) | 8.31994e-5 | 1.000081 |
| (1.2,-0.4,0.6) | 5.20253e-5 | 1.000050 |

Errors decrease at all four cutoffs; the final cutoff is 2^-18. The
60/90-digit comparison differs by less than 1e-49. These finite-cutoff
errors are not precision errors and were not extrapolated by a fit.
Scalar ODE, both transverse conditions, trace identities and scalar
projector identification pass separate checks. Six independent radial
norm integrations agree with the boundary formula within 2e-48 relative
error. The predicted log coefficient pi^2 k^4/8 is also checked.

The [protocol](holographic_bulk_inverse_protocol_20261004.md) preserves
the original targets, failure and prospective amendments. The
[script](../scripts/holographic_bulk_inverse.py) and
[tests](../tests/test_holographic_bulk_inverse.py) implement the checks.
The [report](../data/derived/holographic-bulk-inverse-v1/report.json) retains
both literal and trace-reconstructed branches and input hashes.

## Verification

The focused suite passed 16 tests. Full regression passed **378 distinct
tests = 301 holographic + 67 entropy + 10 citation**. The focused tests
are included, not added twice. The final independent review is complete
and its agent is closed. It did not rerun parent numerical tests; its
analytic and symbolic checks are documented separately.

All 15 computational report checks pass. Report SHA256:
`997863afefdbf74c22b0e17095d327fdbddd05601ae867d5a0cf74b91e2b46e3`.
Final independent review SHA256:
`69592060e08048dc224f49661da18c6875943fbc5266e4bd3db331db56fc639e`.
The standalone report replay passed. All parent command sessions are
terminal; local document links and every report/primary input hash were
verified. The full objective remains ACTIVE, not complete or blocked.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_inverse.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_entropy*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_citation*.py'
```

Primary source retrieved October 4, 2026:
[hep-th/9902042v1](https://arxiv.org/pdf/hep-th/9902042v1), Section 5.
The exact [PDF](../data/raw/holographic-bulk-inverse-v1/hep-th-9902042v1.pdf)
and [extracted text](../data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt)
are archived and checked against pinned SHA256 receipts in the script.

## Next Work and Claim Limits

Next derive the real-time mixed causal response and SK composition using
the same qualified Euclidean inverse. Preserve its projector contribution,
oriented canonical junction data, equal-time distributions and both signs
of modular flow. Then calculate the actual HW charge and selected diagram,
with the residual stress-volume and missing matter terms retained.

The interacting source/counterterm ledger, reduced-state map and independent
feasibility decision before adapting to the affine replica state remain
required. Causal-fold, HW-charge, selected-diagram, full-order-G,
certified-rounding and new-physics claims remain FALSE. No unification,
string completion, many-worlds evidence or astronomical discovery follows.
