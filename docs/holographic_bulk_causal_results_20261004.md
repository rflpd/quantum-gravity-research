# Causal Batch Results

October 4, 2026. The unchanged
[bulk-reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md)
remains **ACTIVE**. This batch establishes an interior modular identity,
checks canonical sign/state logic, and rejects one uncorrected way of
cutting the actual covariant graviton kernel. It does not complete the
physical AdS3 source fold, surface charge or selected entropy diagram.

## Main Finding

The complete covariant transverse-traceless projector has a nonzero
discontinuity at separated timelike points. Consequently this same
uncontracted covariance cannot be represented solely by homogeneous
Einstein graviton modes. The [independent review](holographic_bulk_causal_review_20261004.md)
confirms the exact algebra and this bounded conclusion.

This is a mathematical obstruction to a shortcut, not evidence against
GR or the whole published calculation. Contraction with conserved sources
can remove projector gradients under appropriate boundary conditions.
Here those conditions require work: the actual source is boundary-supported,
its Euclidean finite boundary pairing survives, and restricting the time
interval creates joins. We must calculate their contribution, not declare
it zero. No new particle, observation or theory of everything was found.

## Numerical Evidence

The [argument](holographic_bulk_causal_argument_20261004.md) gives the
analytic derivations. The [prospective protocol](holographic_bulk_causal_protocol_20261004.md)
fixes inputs and thresholds. The [script](../scripts/holographic_bulk_causal.py),
[tests](../tests/test_holographic_bulk_causal.py) and
[report](../data/derived/holographic-bulk-causal-v1/report.json) preserve
the reproducible implementation and numerical evidence.

For the actual continued projector, the frozen three-angle results are:

| Timelike angle | Analytic i Disc S | Final regulator relative error |
| --- | --- | --- |
| 0.4 | -4.725684949342616 | 3.91894e-9 |
| 0.9 | -0.19865694389970504 | 1.42207e-9 |
| 1.3 | +0.26106813217539576 | 2.28694e-10 |

Errors decrease at epsilon=1e-3,1e-4,1e-5. Independently applying the
radial tensor operator to the complete continued inverse reproduces the
projector discontinuity to about 1e-60 at 60-digit working precision.
This is computational agreement, not a certified floating-point bound.
The review independently supplies the exact witness 2/pi at theta=pi/2;
it did not rerun the parent's numerical suite.

For the actual interior AdS-Rindler mixed leg, the null-root distribution
pullback equals the modular boost of the Euclidean kernel. Scalar and
full covariant-Hessian comparisons agree to about 1e-60. Separate
regulated null-cut integrals converge monotonically; final relative
errors are 9.54076e-5, 6.00166e-4 and 1.02526e-4. These are finite-cutoff
errors, distinct from the high-precision analytic-identity comparisons.
Neither the horizon distribution nor its HW charge is inferred.

Finite oscillator controls reproduce the oriented -1/2 canonical Dyson
fold in free and interacting-prepared ground/thermal states. Maximum
fixed-state error is 4.615e-10; prepared-state error is 2.673e-9, below
the frozen 1e-7 threshold. The first preparation correction cancels in
the commutator, but the equal-time Wightman preparation derivative is
0.1036140585322881 rather than zero. This explicitly distinguishes the
two claims. These controls are not a physical AdS3 graviton regulator.

The initial mpmath matrix-constructor error, which generated zero tensors
and stopped at a zero-denominator exception, is retained in the protocol.
The corrected explicit matrix construction has a nonzero H=-g regression
guard. No target or tolerance was adjusted to conceal the error.

## Verification and Receipts

Full regression passed **396 distinct tests = 319 holographic + 67 entropy
+ 10 citation**. The 18 tests in this batch are included, not added twice.
All 16 computational report checks pass; the standalone saved-report
replay also passes. The independent reviewer finalized its artifact and
was closed. All parent command sessions are terminal. Local links and
report/source input hashes are checked separately from the physics tests.

Report SHA256:
`6c95262ba42c65490dcf14691d2439d3d426854040e332388bacdda3c37b92c2`.
Final review SHA256:
`4d03a43ed5ff8396d2e356596eba612599d63ba3e648839ad97f0410f4287e0d`.
The report also hashes the protocol, argument, code, tests and unchanged
Euclidean inverse report. Earlier physical and replica baselines remain
unchanged.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_causal.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_entropy*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_citation*.py'
```

New primary source: [Skenderis and van Rees, 0805.0150v2](https://arxiv.org/pdf/0805.0150v2),
version July 23, 2008, retrieved October 4, 2026. Its
[PDF](../data/raw/holographic-bulk-causal-v1/0805.0150v2.pdf) SHA256 is
`dffbb41c3d0d0b861a94a298bda6f72a77dfdc9429712c18ff1c58036aa25298`;
[extracted text](../data/derived/holographic-bulk-causal-v1/0805.0150v2.txt)
SHA256 is `511bfd67d1ab093385730413a489158e38e0ea4e4888606151866bce23b43eb4`.
It motivates deriving canonical joins by action stationarity; it does
not establish the current constrained graviton cut. The earlier archived
kernel paper and selected-diagram paper remain the other primary inputs.

## Next Discriminator

Use the augmented Green identity on a finite regulated slab, retaining
the projector-volume defect and the derivatives of the time windows.
Derive the canonical join and constraint contributions from the same
action. Contract with the actual source/stress legs and record every
radial, time-join and subregion boundary contribution. The known Euclidean
finite boundary pairing is a required consistency check.

Only then compare the completed causal response against the unfitted
3G H_L C_f and calculate the HW surface charge and selected diagram.
The full matter/counterterm ledger, reduced-state matching and independent
feasibility decision are still required. Physical AdS3 fold, HW charge,
selected diagram, full order-G entropy and new-physics flags remain FALSE.
