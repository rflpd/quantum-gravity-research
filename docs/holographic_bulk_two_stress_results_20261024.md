# Actual-source two-stress response and a missing trace sector

2026-10-24. This batch identifies and checks matter contractions that the
product of mean stresses does not supply. In particular, the crossed
single-real-scalar block has a strictly positive double trace for the actual
opposite-cap preparation. It cannot be treated as the old traceless mean
source. This is a qualified physical-input result, not a graviton-exchange
value, entropy coefficient, novelty claim or empirical discovery.

## What changed in the physical ledger

The [status audit](holographic_bulk_physical_status_audit_20261024.md)
found that several October 4 NEXT entries were superseded by the later
initial-data, finite two-leg, time-join and continuous trace/TT work. It also
found no completed equivalent of the new normalized two-stress derivative.
The audit is a scoped file review, not a replay of all historical evidence.

The [derivation](holographic_bulk_two_stress_argument_20261024.md) keeps
the original canonical minimally coupled real scalar, Q=:O^2:/sqrt(2),
compact cylinder ket source and reflected bra. At separated Euclidean
bulk points, its normalized mixed ket/bra source derivative decomposes into

```
M = M_mean + M_cross + M_line.
```

M_mean is the product of the first mean-stress responses. M_cross comes
from connected scalar contractions between both source insertions and
both stress vertices. M_line contains a bulk scalar propagator joining
the stress vertices; after a graviton contraction it has one-body dressing
topology. This is not a Wick reduction of an interacting connected amplitude.
The scalar theory in this integrand is the Gaussian reference; interactions
enter later through the explicitly uncomputed gravitational contraction.

The independent eight-field Wick expansion retains 60 of 105 matchings
after individual normal ordering. Four cancel against the source
normalization denominator. The remaining 8 mean, 16 crossed and 32 line
matchings reproduce the inverse-covariance derivative, including the two
1/sqrt(2) composite factors. Thus keeping just M_mean omits definite terms
in this same source family, rather than choosing an equivalent representation.

This ledger concerns cross-cap source derivatives, not a new cross-cap
bilocal deformation. Same-cap derivatives, metric-dependent source vertices,
seagulls, counterterms and reference terms remain outside the evaluated
integrand. Vertex regions and the original fold still determine which
terms belong to the paper's selected diagram; topology names alone do not.

## Actual-source numerical evidence

The [frozen protocol](holographic_bulk_two_stress_protocol_20261024.md)
used two separated bulk point pairs and four independent source/angle
settings. Eight cases ran with eight workers, one BLAS thread each, in
1.73 seconds. There were only eight independent jobs; no dense production
or 32-worker allocation was needed. All eight original gates pass.

| Check | Maximum discrepancy |
| --- | ---: |
| Direct Wick matching versus three-block formula | 3.509e-16 relative |
| Canonical boundary jets versus 50-digit differentiation | 3.711e-16 relative |
| Separated scalar KG equation, both arguments | 1.671e-52 on the declared scale |
| Source time order 32 to 48 | 9.786e-9 relative |
| Angular order 64 to 96 | 2.991e-15 relative |

The retained coarser time24 diagnostic differs from time48 by up to
1.083e-6. It was not the preregistered refinement baseline and was not
promoted after observing results. Refinements are numerical comparisons,
not certified continuum or floating-point bounds.

At the fine settings, the component-array norms (mean, crossed, line) are
(9.043e-8,1.148e-7,2.124e-7) for the first pair and
(8.402e-8,1.015e-7,9.051e-8) for the second. These compressed-component
norms depend on the chosen coordinates and are descriptive diagnostics,
not invariant strengths, entropy fractions or evidence for a new force.

A [separate direct source-pair check](holographic_bulk_two_stress_replay_protocol_20261024.md)
integrates every ket/bra node pair on a deliberately separate coarse
time12/angle20 grid, rather than factoring the source moments first.
All 108 entries agree with the factored implementation to8.655e-16 relative
in the combined norm. Saved norms/refinements reproduce exactly; all
recorded hashes match. Its three gates pass. This is an implementation
cross-check, not an independent continuum or gravitational calculation.

## Exact trace obstruction and required completion

The [trace supplement](holographic_bulk_two_stress_trace_20261024.md)
derives, with f_b the positive global kernel denominator and
R_bc=cosh(tau_b-tau_c)-cos(phi_b-phi_c),

```
tr S(B_b,B_c) = (9/8) R_bc B_b B_c/(f_b f_c).
```

The same-point leg has b=c and zero trace. Opposite caps have a positive
Euclidean gap, so R_bc>0 and the crossed double trace is strictly positive,
including after the actual positive source integration. This establishes
a structural distinction without relying on the two numerical examples.

The independent positive-form integral checks the saved canonical tensors:

| Bulk pair | Crossed double trace | Relative agreement |
| --- | ---: | ---: |
| 0 | 1.45068632267729e-7 | 8.882e-16 |
| 1 | 9.5904138163941e-8 | 5.330e-15 |

The mean double trace is zero within6.740e-17 relative to the crossed
value. All three trace gates pass. A physical contraction needs the trace
and constraint sectors, even though an old same-point source was TT.

The existing product identity supplies a particular conformal response:
psi=-pi*G*B_b*B_c, h_conf=2 psi g. The remainder
S-E[h_conf]/(8*pi*G) is conserved and traceless. This is a decomposition
of the fixed minimal theory, not a change to an improved scalar action.
Its boundary and homogeneous completion are still required.

## Contact and feasibility limits

The [contact supplement](holographic_bulk_two_stress_contact_20261024.md)
distinguishes smooth mean/cross blocks from the differentiated Green
function in M_line. For a locally O(1/d) Euclidean TT kernel, the first two
have integrable compact coincidence envelopes. A naive absolute line-block
envelope is not integrable, but that alone does not prove a divergence.

An exact flat de Donder principal-symbol control shows how the separated
leading singularity can cancel while a Green-function delta remains.
A common heat-cutoff contact product integrates to
1/[4 sqrt(2) pi^(3/2) sqrt(epsilon)]. Nine exact symbolic identities and
three 50-digit radial integrals pass all four gates. Omitting the trace
piece in the tensor control gives -13/3 instead of zero.
This control is neither our AdS TT covariance nor its renormalization.
It demonstrates why separated-point agreement cannot justify dropping
one-body dressing or fixing its contact subtraction.

The physical kernel, source metric variations, composite normalization,
conformal-boundary and coincidence prescriptions, modular continuation,
QES charge, and independent full entropy sum remain open. A finite source
gap does not remove a coincident bulk-vertex or joint boundary limit.
Follow the [next decision](holographic_bulk_two_stress_decision_20261024.md)
before any integrated missing-matter production.

## Reproducibility and review status

New scripts: holographic_bulk_two_stress.py, its replay, contact and trace
supplements. All refuse to overwrite their existing outputs. Six retained
JSON files total87468bytes. All four commands exited0. Sixteen recorded
input-hash entries were rechecked. No frozen old source or report changed.
Dense progress-0672 and manifest hashes are unchanged; no per-field dense
re-audit is claimed.

```
report.json        83868c015b7e7fa74955eb49fa8b50c96493c9b224357fa0027ac90d62a3b374
replay.json        dcb20aff6af8c3b78aeec78170c40e655e32e0bc12bba64ed5ac9d408ff9bddf
contact-check.json 0c7ac09970d3587ee974ec850c98490f1476eed3dff4591f151636f298c6d90b
trace-check.json   80a886e566b5aa533ebfefdfa37962542d9a800aad1e1af595464c7b31dd3f09
```

The [completed separate analytic model review](holographic_bulk_two_stress_review_20261024.md)
accepts the normalized decomposition, trace completion and contact controls;
no correction was required. It independently checked Wick counts and exact
polynomial contractions, the scalar Green normalization, and the general
de Donder contraction. Its synthetic covariance check is a polynomial
control, not physical source evidence. It read but did not rerun the parent
numerical receipts. The review explicitly withholds identification of the
physical integrated contraction and entropy. Review SHA256:
`6159916ed6bb9786600393337339f7ae313f3a587ac4e918735d6ce770c6739b`.
All parent computations are terminal and the reviewer is closed.
This is model scrutiny, not human peer review. No external contact occurred.
The full original reconstruction goal remains active and incomplete.
