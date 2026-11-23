# Causal Boundary Flux Results

October 4, 2026. Goal ACTIVE. This is a bounded numerical and analytic
checkpoint, not the selected modular-Witten diagram or a full entropy result.
See the [argument](holographic_bulk_boundary_argument_20261004.md),
[protocol](holographic_bulk_boundary_protocol_20261004.md),
[independent review](holographic_bulk_boundary_review_20261004.md), and
[machine-readable report](../data/derived/holographic-bulk-boundary-v1/report.json).

## What Was Calculated

The complete TT radial flux over the future Poincare half-space is paired
with exact advanced external profiles exp(-p s+ikY), p=1 and k=0,.4.
The observation is fixed at (z,t,Y)=(1,0,0). Both direct and reflected
causal branches, all six observation tensor components, and the source
mixed radial terms are included. There is no fitted coefficient.

Relative tensor differences from the unfitted boundary Hessian target:

| Source depth e | k=0 | k=.4 |
| --- | --- | --- |
| .25 | .139152893 | .139354737 |
| .125 | .067984257 | .067798158 |
| .0625 | .033717192 | .033574557 |
| .03125 | .016815536 | .016736836 |
| .015625 | .008388687 | .008351544 |

These are finite-cutoff differences, not claimed numerical integration
errors. No power law is fitted and no extrapolated coefficient is used.
At the smallest depth the mixed term still has about .041 of the target
norm; dropping it would increase the difference from about .0084 to .0495.

## Different-Method Check and Failures

The nonsingular complete Euclidean kernel, circular Bessel-J angular
moments, and independently refined radial quadrature give finite-depth
fluxes agreeing with the causal finite-part route after the declared Wick
rotation. Relative differences are 1.85e-8 and 2.20e-8 at e=.25,
2.38e-9 and 4.45e-9 at e=.0625, and 1.33e-5 and 9.89e-6 at e=.015625.
All pass the unchanged 1e-4 gate. The weaker smallest-depth agreement is
retained; higher arithmetic precision does not certify all those digits.

The qualified algorithm uses exact rapidity moments and a 40-digit
finite-part cosine transform, with separate 60-digit arithmetic and tail
refinement checks. The largest trace residual across qualified runs is
1.85e-24. Regular-tail Gauss nodes/weights remain double precision.

Retained failed branches are essential controls: the original whole
reflected-halfline approximation gives target differences 325,158,124
under degree refinement. Splitting that interval but retaining the earlier
floating contraction gives trace residual 7.07e-6, failing the unchanged
1e-7 gate. Wrong time-index raising and reversed ordering are also detected.
These are numerical/convention failures, not evidence against physics.

## Analytic Claim and Its Limit

The independently authored review derives a compact smooth-test estimate
`R_e[j]=O(e(1+|log e|))` for the exact advanced scalar prescription,
including the mixed radial term and the merging null surfaces. The separate
[adversarial audit](holographic_bulk_boundary_challenge_20261004.md) found
no counterexample to those estimates under their fixed-compact hypotheses.
The numerical report does not certify this proof. Neither AI review is
external expert review, and the inherited corrected inverse remains an input.

The same review identifies a concrete obstruction: taking the radial
limit first at fixed imaginary contour width in a naive one-sided scalar
integral removes the required boundary contact. Therefore the compact-test
statement does not justify arbitrary regulator interchange. Original
Rindler region boundaries, sharp corners, the cap join and projector source,
and infinite modular endpieces remain required.

The challenge sharpens this to a simultaneous-limit counterexample:
eta=kappa*e leaves only the scalar contact fraction
`1-3 beta/2+beta^3/2`, beta=kappa/sqrt(1+kappa^2). At kappa=1 this is
`1-5/(4sqrt(2))`, approximately .1161, not1. This concerns the truncated
scalar prescription, not the complete contour with its endpoint terms.
The actual Rindler radial cutoff is a sloping Poincare surface; a separate
graph-restriction estimate and normal-tilt terms are required. Directly
substituting the graph into a fixed-depth distribution bound is not a proof.

The mode profiles are not the prepared source state. A full future
Poincare flux is not the original Rindler vertex fold. No renormalized
entropy, full-order-G result, new physics or unification is established.

## Reproduction and Provenance

All 18 report gates and complete saved-report replay pass. The 25 focused
boundary tests pass. Broad regression verification passes 536 distinct
tests: 459 holographic (including the 25 new tests), 67 entropy and 10
citation tests. All parent numerical and test sessions are terminal.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_boundary.py --verify --workers 32
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_boundary.py'
```

The report retains failed and qualified runs, local geometry/full-tensor
controls, nine input hashes and four primary-source receipts. Creation is
exclusive-write; replay recomputes numerical results and checks provenance.

A documentation parser check initially failed because the frozen protocol's
plain mathematical `H[q](anchor)` was interpreted as a Markdown link to
`anchor`. This is a formatting defect, not a missing research artifact.
The properly formatted equation is in the argument above. The hashed
protocol is preserved unchanged; do not silently rewrite its provenance.

Report SHA256:
`57a0f11c83cee06072dd32a28b4141bff79a6c5dc2603e90c1bd873d8d8c1456`.

Frozen review SHA256:
`c29f6667c0ba122d2dcef0037533e3dc24e68aa953a9a940ba0895691f474607`.

## Next Decision

Under the [user-approved strategy](holographic_discovery_strategy_20261004.md),
use the completed challenge to formulate the original-region,
finite-regulator fold with all face terms and qualify the radial graph.
Its decision criterion is
whether the local boundary mechanism can be used there without discarding
endpoint contacts or substituting a different integration region. More
digits on the present modes alone would not settle that question.
