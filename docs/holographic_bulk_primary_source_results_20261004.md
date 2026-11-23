# Conditional Primary Source Entropy Target

October 4, 2026. This batch produces an independent numerical diagnostic
for the full SOURCE-family entropy in an explicitly specified unit-primary
scheme. It does not compute the missing physical bulk terms. It also
exhibits why the order-G source definition must be matched before comparing
the completed bulk sum to any target. The original goal remains active.

Read the [derivation and operator dictionary](holographic_bulk_primary_source_argument_20261004.md),
[source protocol](holographic_bulk_primary_source_protocol_20261004.md), and
[energy protocol](holographic_bulk_primary_ledger_protocol_20261004.md).
The numerical artifacts are the [source report](../data/derived/holographic-bulk-primary-source-v1/report.json)
and [conditional ledger report](../data/derived/holographic-bulk-primary-ledger-v1/report.json).
The [completed independent analytic review](holographic_bulk_primary_source_review_20261004.md)
supports the auxiliary representation, factors and conditional operator
dictionary. It is internal AI review, not external specialist validation;
the reviewer did not rerun the parent numerical tests.

## What Was Calculated

The fixed compact Euclidean source couples to the dimension3 composite
at leading order. For an explicitly UNIT-normalized interacting primary
continuation, conformal symmetry fixes the modular two-point bilinear.
An auxiliary scalar canonical energy evaluates that bilinear without
using our physical graviton or shape coefficient as an input.
This auxiliary dimension3 scalar is a computational representation, not
the physical dimension3/2 scalar and not a new field in the model.

At a=tan(pi/8), keeping the CYLINDER source fixed:

| Quadratic preparation coefficient or derivative | Numerical diagnostic |
| --- | ---: |
| Q0, source relative entropy | 7.61842168658e-7 |
| partial_D Q at D=3 | -1.67064574719e-6 |
| E0, global energy | 5.87284838539e-6 |
| K0, boundary modular energy | 2.52064809918e-6 |
| S0=K0-Q0, boundary entropy | 1.75880593053e-6 |

These are lambda^2 coefficients; the corresponding second derivatives
are twice these values. The current fixed-action binding calculation gives
TOTAL Delta_Q=3-4.5G, at fixed physical one-body dimension and zero finite
independent scalar quartic. The older formal VMFT value -9G is not used.

The CONDITIONAL unit-primary targets are:

| Coefficient multiplying G lambda^2 | Numerical diagnostic |
| --- | ---: |
| Q1, relative entropy | +7.51790586234e-6 |
| K1, modular energy | +1.97128093355e-5 |
| S1=K1-Q1, entropy | +1.21949034732e-5 |
| Previously established shape coefficient | -6.44092847391e-7 |
| Required fixed-surface remainder S1-C_shape/G | +1.28389963206e-5 |

The last row is a CONSTRAINT for a future independent calculation. It is
not a computed matter contribution, a proved cancellation or permission to
fit an unknown normalization. The primary lift still must be matched to
the physical composite prescription used by the modular diagram.

## Verification

The direct source kernel and independent Jacobi-mode fields agree to
1.08e-13 on the tested points/dimensions. Source and mode-shell refinements
are separate. Integrating the global wedge with the source kernel agrees
with a Poincare half-disc calculation using Jacobi modes to7.64e-13 over
three interval radii. Full-slice classical energy agrees with the spectral
sum to8.99e-15, independently checking normalization.

Source refinement changes the central-radius coefficient and derivative
by at most4.55e-13. Increasing radial order192to256 changes the dimension
derivative by at most9.74e-9 over all three radii. Direct source-logarithm
derivatives agree with a central dimension difference to2.55e-7 at the
finest step; the error decreases by approximately four on step halving.
The analytic energy derivative has analogous independent moment and
finite-difference checks. These are convergence diagnostics, not certified
quadrature enclosures or finite-G error bounds.

All9source gates and6energy-ledger gates pass, with fresh full replays.
All368bulk tests pass in120.961seconds, including8new tests.21unique
input hashes from the new and preceding shape reports were verified.
No old frozen report or script was changed.

## Why the Scheme Gate Matters

At fixed source, an allowed finite source-operator rescaling
Q_G->(1+zG)Q_G changes Q1 by2zQ0. For z=1 the change here is
1.52368433732e-6. The entropy coefficient changes by3.51761186105e-6.
Leading free-state matching alone therefore does not determine the answer
at the order being tested. Compensating the source leaves the same physical
preparation; we are diagnosing a missing convention, not new physics.

The proposed OPE-normalized branch has an explicit relation to the primary
branch through C_OOQ and a subtraction scale, as derived in the argument.
Its equality to the paper's normal-ordered symbol has NOT been established.
The paper defines O^(2)=:OO: in its double-trace discussion but the inspected
passages do not fix the finite normalization needed for this comparison.

NEXT: match the composite/source renormalization and carry its identified
order-G tangent correction into the physical matter ledger, while continuing
the original unprojected contour and two-charge surface accounting. The
comparison target must remain independent of the calculation being tested.
Do not spend another batch increasing this auxiliary diagnostic's precision.
No affine-state identification or full selected diagram has been completed.

## Reproduction

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_primary_source.py --workers 8 --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_primary_ledger.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py' -q
```

Source report SHA256:
611408f2c4fd0619935cb67af183bfe54eab799b32b50933e9b3f29b6a22832b

Conditional ledger report SHA256:
57649ae708fbf7e3585299173b3110a1473ccdc611b11e4f702a43fa40e90022

Review SHA256:
3fb2225efc0c358a5e6a631eed05ff60f3929d2a629b7500328564885fa5895f
