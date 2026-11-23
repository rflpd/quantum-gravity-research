# Primary boundary benchmark matched to the new bulk interval

2026-10-24. For the existing affine primary/vacuum mixture, fixed physical
Delta=3/2 and interval half-width alpha=pi/4, the complete tree boundary
coefficient is

```
D(rho_p || rho_v) = p^2 [Q0+G Q1+...] + o(p^2),
Q0 = 3pi/8-34/35 = .206668673667601...,
Q1 = .12264401624... .
```

The quadratic entropy contribution is -G p^2 Q1. This is a new interval
evaluation of the already completed October1 correlator, not a new
amplitude or an independent bulk entropy reconstruction. It supplies
the same-state, same-interval benchmark for the preceding bulk primary
control. It is not the finite-T wavepacket answer or the pure double-trace
source answer. Higher powers of G and p remain uncontrolled.

## Correcting the research state

The recent restart missed later October1 results after reading its early
four-point-interface note. The [status correction](holographic_interacting_status_correction_20261024.md)
records the exact affected claim and existing evidence. Full three-pairing
F1, primary Q1 and the moving local-primary coefficient already existed.
The historical report hashes and their later recorded code hashes were
checked before reuse. No result was overwritten or relabeled as new.

The original amplitude includes all exchange pairings, the pinching-pole
contribution and regular terms with the fixed source normalization. It
specializes Costa, Goncalves and Penedones,
[arXiv:1404.5625v1](https://arxiv.org/abs/1404.5625v1), through the archived
October1 derivation and independent analytic review. No binding or
replica target is used to fit the new interval value.

## Verification

The [prospective protocol](holographic_primary_matching_protocol_20261024.md)
and [new driver](../scripts/holographic_primary_matching.py) preserve
the old scientific implementation. Nine jobs used nine processes from
the permitted32, one numerical-library thread per process. Session21729
completed exit0 in1.840seconds; all12main gates passed. There was no
failed numerical launch in this batch. The saved-array replay passed
all3gates with maximum absolute difference5.552e-17.

| Check | Absolute difference |
| --- | ---: |
| Replay of old alpha=.3 coefficient | 0 at saved binary64 precision |
| Compact-x32/64 nodes | 3.249e-12 |
| Compact-x64/96 nodes | 1.293e-14 |
| Base/refined Mellin settings | 1.040e-13 |
| Shifted Mellin contour | 1.222e-15 |
| Mellin pole count256/512 | 1.725e-12 |
| Frequency extent10/12 | 1.527e-16 |
| Compact-x versus modular-time integral | 5.829e-16 |

The refined Q1 is .12264401624268727. Its reviewed Mellin bound covers
3.795e-13 in exact arithmetic, rounded upward here. It covers pole
truncation, frequency lattice spacing and window only. It does not
cover final Gauss quadrature, floating arithmetic, pole-evaluation
rounding or physical higher orders; it is NOT a total error bar.
Refinement differences are diagnostics, not substitutes for those bounds.

The old analytic-series API is deliberately restricted to alpha<pi/6;
its combined explicit-pole-series certificate also needs A<R0<1/2.
It was not called at alpha=pi/4. Instead the direct integral is within
its already reviewed alpha<pi/2 domain, and a separate modular-time
variable checks the final measure and factor. All node weights, channels
and cross-ratios are retained; scalar replay sums channels independently.

## Relation to the unfinished bulk calculation

The earlier conditional shape coefficient for the SAME primary and
interval is -.9496739983793876. It is a shape-dependent difference from
a fixed reference cut, whereas -Q1 is the combined boundary entropy
coefficient. They are not expected to be equal and are not added here.
The driver explicitly records that it has neither appended the shape
term nor inferred a missing bulk correction from their residual.

The October24 [fixed-X decision](holographic_mixed_fixedX_decision_20261024.md)
provides a conditional matching equation. It still requires an
independent physical interacting reference/tangent construction, a
common algebra/operator and regulator, any gravitational/edge entropy,
and confirmation of the full leading shape force. The boundary result
does not compute these inputs or validate the separate published
pure-source volume and surface calculation.

NEXT use the already existing F1 for the finite-T four-leg problem only
after its ordered contour, complex powers and interchange conditions
are established. The [parallel contour review](holographic_mixed_interacting_contour_review_20261024.md)
is the separate feasibility assessment; this real-positive-cross-ratio
benchmark does not settle it. The review subsequently supplied a tree
convergence proof and the [bounded complex adapter check](holographic_mixed_complex_exchange_results_20261024.md)
passed. Full source integration still needs its phase-sensitive budget
and a feasible smearing method. Preserve the full independent reconstruction
goal. Do not start new dense production or repeat this benchmark for digits.

## Reproduction

An independent output directory is required:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_primary_matching.py --output data/derived/holographic-primary-matching-independent --workers 32
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_primary_matching.py --output data/derived/holographic-primary-matching-independent --replay
```

Original report SHA256:
`3a54996efe3b63a5ce91447d300ea58b58eb98eaf350dec0642c82201539191f`.
The report records all input and case hashes; replay.json records the
report hash and its own checks. All numerical sessions are terminal.
No new dense production, external contact or discovery claim occurred.
